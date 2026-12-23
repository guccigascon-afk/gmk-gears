// Linked to the actual JUCE processor, including its APVTS and engine call tree.
#define VDL_RT_GUARD_ONLY
#include "rt_probe.cpp"
#include "PluginProcessor.h"
#include <string>
int main(){
    juce::ScopedJuceInitialiser_GUI init;
    for(double sr:{44100.,48000.,96000.,192000.}){
        VdlProcessor processor;processor.prepareToPlay(sr,8193);
        const int wantLat=sr>=176400.0?71:77;   // PDC the host is told (engine delay checked by probe_fr_delay.cpp)
        std::printf("fs %.0f latency %d\n",sr,processor.getLatencySamples());if(processor.getLatencySamples()!=wantLat)return 4;
        juce::AudioBuffer<float> buffer(2,8193);juce::MidiBuffer midi;
        for(int n:{0,1,17,64,257,8193})for(int b=0;b<16;++b){
            buffer.setSize(2,n,false,false,true);
            for(int c=0;c<2;++c)for(int i=0;i<n;++i)buffer.setSample(c,i,(float)(.8*std::sin(.013*(b*n+i))));
            for(const char* key:{"drive","speed","mode","eq","output","bypass"}){
                auto* p=processor.state.getParameter(key);p->setValueNotifyingHost(b%2?1.0f:0.0f);
            }
            armed=true;processor.processBlock(buffer,midi);armed=false;
            for(int c=0;c<2;++c)for(int i=0;i<n;++i)if(!std::isfinite(buffer.getSample(c,i)))return 3;
        }
        processor.releaseResources();
    }
    // Stop/start: after loud programme with moving knobs, a host that re-activates the plugin (prepareToPlay) or stops processing
    // (reset(), called by the VST3 wrapper) must get the output of a fresh instance, bit for bit.
    bool clean=true;
    for(double sr:{48000.,192000.})for(int mode=0;mode<3;++mode)for(int how=0;how<2;++how){
        VdlProcessor fresh,used;fresh.prepareToPlay(sr,512);used.prepareToPlay(sr,512);juce::MidiBuffer midi;juce::AudioBuffer<float> a(2,512),b(2,512);
        for(int k=0;k<40;++k){for(const char* key:{"speed","mode","eq","bypass"})used.state.getParameter(key)->setValueNotifyingHost(k%4==0?1.0f:(k%4==2?0.0f:0.5f));
            for(int c=0;c<2;++c)for(int i=0;i<512;++i)b.setSample(c,i,((k*512+i)/60)%2?.9f:-.7f);used.processBlock(b,midi);}
        for(auto* q:{&fresh,&used})for(const char* key:{"speed","mode","eq","bypass"}){auto* p=q->state.getParameter(key);
            p->setValueNotifyingHost(key==std::string("mode")?float(mode)/2:p->getDefaultValue());}
        if(how){armed=true;used.reset();armed=false;}else{used.releaseResources();used.prepareToPlay(sr,512);}
        float worst=0;int first=-1;
        for(int k=0;k<20;++k){for(int c=0;c<2;++c)for(int i=0;i<512;++i){const float x=.3f*std::sin(.05f*float(k*512+i));a.setSample(c,i,x);b.setSample(c,i,x);}
            fresh.processBlock(a,midi);used.processBlock(b,midi);
            for(int c=0;c<2;++c)for(int i=0;i<512;++i){const float d=std::abs(a.getSample(c,i)-b.getSample(c,i));if(!(d<=0)){worst=std::max(worst,d);if(first<0)first=k*512+i;}}}
        if(first>=0)clean=false;
        std::printf("%s fs %.0f mode %d after %s: max difference to a fresh instance %.3g\n",first<0?"PASS":"FAIL",sr,mode,how?"reset()":"stop/prepareToPlay",double(worst));}
    if(!clean)return 5;
    std::printf("JUCE processBlock: alloc=%lu free=%lu\n",allocations,frees);return allocations||frees?1:0;
}
