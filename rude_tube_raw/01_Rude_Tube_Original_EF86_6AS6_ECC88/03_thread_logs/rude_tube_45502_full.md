# GroupDIY Thread 45502: The Rude Tube (Full Archive)


---
## PAGE 1

### Aug 23, 2011 | **bernbrue** (2011-08-23T07:19:52+1200)
Pcbs for the Rude Tube IVORY are available here:

http://groupdiy.com/index.php?topic=53011.0

Hi there,
the Performer has been put on the shelf for a while. The new "The Rude Tube ivory" is on the bench right now. Why always making nice stomp boxes for guitarists? Since I´m a keyboarder and my Motif ES8 has so much space to put things on it I thought of a tube booster for keyboards. It´s a very simple, fender blackface style tube booster with a single russian 6N2P EV for each channel. It´s going to be made p2p and powered by an external stock chinese mic psu. More to come after my holidays.

Update: 1st channel works like charm. Sounds absolutely amazing!!

Update: 2nd channel works as well. I was concerned about the chinese tube mic psu not being beefy enough to provide 2 tubes with current, but it works fine. The CRAZY CHAIN mode is just fantastic. It connects the output of the first channel to the input of the second channel. It distorts like hell. The varible B+ doesn´t work as I thought. Voltage from variable pattern switch is not beefy enough to provide the B+ for two tubes (goes down to 12V or so). The 3 band tone stack is very nice. I´ll keep you up to date.

Update: made some demo tracks

unprocessed file: http://twin-x.com/groupdiy/displayimage.php?pos=-5097

Rude Tube Ivory treated with various Setting in real time while recording: http://twin-x.com/groupdiy/displayimage.php?pos=-5096

For download:

http://twin-x.com/groupdiy/albums/userpics/rude_tube_keys_test_clean.mp3

http://twin-x.com/groupdiy/albums/userpics/rude_tube_keys_test_various_setting.mp3

	

	
	
		
		

		
			
			{
				"lightbox_close": "Close",
				"lightbox_next": "Next",
				"lightbox_previous": "Previous",
				"lightbox_error": "The requested content cannot be loaded. Please try again later.",
				"lightbox_start_slideshow": "Start slideshow",
				"lightbox_stop_slideshow": "Stop slideshow",
				"lightbox_full_screen": "Full screen",
				"lightbox_thumbnails": "Thumbnails",
				"lightbox_download": "Download",
				"lightbox_share": "Share",
				"lightbox_zoom": "Zoom",
				"lightbox_new_window": "New window",
				"lightbox_toggle_sidebar": "Toggle sidebar"
			}
			
		
		
	

	
		
	

________________________________________________________________________________________________________
Hi there,
coming sooner or later: The Rude Tube Performer

	

	
	
		
		

		
		
	

	
		
	

	

	
	
		
		

		
		
	

	
		
	

regards
Bernd

===============================================================================================

Hi,
my REDD to CV mod. Really amazing!

finished unit:

	

	
	
		
		

		
		
	

	
		
	

http://www.twin-x.com/groupdiy/albums/userpics/DSCN0013.jpg
http://www.twin-x.com/groupdiy/albums/userpics/DSCN0014.jpg
http://www.twin-x.com/groupdiy/albums/userpics/DSCN0012.jpg

schematic:
http://www.twin-x.com/groupdiy/albums/userpics/CVfinal_tuning.jpg

schematic redrawn for designing the pcb:
http://www.twin-x.com/groupdiy/albums/userpics/RT_-_MB_-_Schematic.pdf

prototype (the beginning):
http://twin-x.com/groupdiy/albums/userpics/TheRudeTube004.jpg

frontpanel:
http://twin-x.com/groupdiy/albums/userpics/TheRudeTube002.jpg

frontpanel fpd file zipped:
http://twin-x.com/groupdiy/albums/userpics/Rude_Tube.zip

The meter cutouts are not very precice, check before having made a frontpanel

audio sample (with switch plops)
http://twin-x.com/groupdiy/albums/userpics/cv_normal_drive_overdrive.mp3

audio sample final version
http://www.twin-x.com/groupdiy/albums/userpics/rude_tube_demo_2.mp3

audio demo with drumloop demonstrating the peak modes and ...... distortion
http://www.twin-x.com/groupdiy/albums/userpics/rude_tube_drums.mp3

regards
Bernd

### Aug 23, 2011 | **flaheu** (2011-08-23T08:08:28+1200)
Amazing !!

Any chance to hear samples  ?

### Aug 23, 2011 | **Kingston** (2011-08-23T09:21:28+1200)
Great and simple implementation with that pentode and peaking filter switch. Thanks for posting.

But there surely must be a typo with that ECC83 substitution bit! It's 12AX7, and so is 6n2p! I'm surprised it works at all with a big output transformer. Don't you have a massive bass cut quite audible?

The real Russian E88CC equivalent is 6N23P, which is even perfectly pin compatible, and will happily drive lines with something like 2:1 or 4:1 output transformer in that parallel configuration. 

Again, 6n2p is basically a 12AX7 and is not even pin compatible! Do not trust those eBay "equivalency" claims. Check datasheets first.

DANGER! DANGER!

In other news, note that 6N1P is often sold as ecc88 equivalent too. It is not. It has higher heater current needs and a weaker plate (will not drive lines as easily). There is no clear 6N1P western equivalent, but it would nevertheless work ok in this configuration with something like a 4:1 output transformer.

### Aug 23, 2011 | **bernbrue** (2011-08-23T10:44:22+1200)
Hi Kingston,
I´ve just started to read about tube theory. The mod was actually done only by trying, just having a vague notion about the theory and the math behind it.

My aim with the substitution of the ECC88 with the russian ECC83 was just to be closer to the real thing but the difference between ECC88 and the russian tube is not really audible. 

At the moment I run the prototype without any input/output tx. Concerning impedance and ratio of the input/output tx I´m a little bit lost. Here I need some help.  

The L pad in front of the 100K drive pot tames the huge amount of gain coming from the EF86. Since the level change when engaging the "overdrive" switch is quite big I would like to have three steps of gain reduction. Is there an easy way to implement this? 

The peak modes are very interesting and the effect is really nice. It could have a bit more intensity, though. Maybe I should try another inductor value . Suggestions are very much appreciated.

Soundwise the "The Rude Tube" is extremly versatile. From creamy triode sound to heavy, rectifier like pentode distortion.

Build it and you know it.

regards
Bernd

### Aug 23, 2011 | **Kingston** (2011-08-23T11:54:53+1200)
bernbrue said:
			
		
	
	
		
		
			My aim with the substitution of the ECC88 with the russian ECC83 was just to be closer to the real thing but the difference between ECC88 and the russian tube is not really audible.
		
		Click to expand...
	

What real thing? There isn't a single design out there where 12AX7/ECC83 is successfully used as a line driver like ECC88/6DJ8 is used here. It all boils down to designing Common-Cathode amplifier stages, and choosing the right - or at least closely related - tube for the task. I can't explain it better than this or in any short way: http://www.aikenamps.com/CommonCathode.htm

The design parameters:  This last stage should not greatly influence the sound of the already distorted signal. Its only task is to mildly and linearly amplify the signal, while trying to pass enough current for the transformer to drive roughly 600-ohm lines.

please proceed very very carefully here. 6n2p is not even the same pinout as either 12AX7 or ECC88, so it isn't a drop in replacement. There's a good chance your heaters are currently wired wrong and the tubes are taking their last breath. They're cheap, but the error could just as well be something more lethal with these voltages.

In fact, forget about this substitution thing for now and use ECC88 or a direct equivalent. For the more discerning, they are also guaranteed to sound better than a 12AX7 in this driver position.

	
		
			
				bernbrue said:
			
		
	
	
		
		
			At the moment I run the prototype without any input/output tx. Concerning impedance and ratio of the input/output tx I´m a little bit lost. Here I need some help.
		
		Click to expand...
	

This explains why it still works, but see the heater comment above why it might not work for too long anymore.

I thought you used the output transformer like in the schematic. That will result in strangeness like bass cuts etc. attenuation. A tube like 12AX7 set up in this very ill way will still (barely) work with modern day high impedance AD converter input, which you are probably using for testing. But this is a happy day, actually lucky day scenario. Connect it to just about anything else (like an output transformer or input of most gear) and you will find out why 12AX7 is never used this way.

	
		
			
				bernbrue said:
			
		
	
	
		
		
			The L pad in front of the 100K drive pot tames the huge amount of gain coming from the EF86. Since the level change when engaging the "overdrive" switch is quite big I would like to have three steps of gain reduction. Is there an easy way to implement this?
		
		Click to expand...
	

Yes there is.

The 750+750 ohm L-pad is a not a good idea in the first place. I can't imagine the EF86 being too happy driving this less than 1k load, and it's always on. In fact I'm surprised you don't have strange side effects from having done that, too. This L-pad (in other words a voltage divider) should be in the range of something like 50k-200k for the tube to be relatively happy. In fact you could just use another 100k divider, right next to that "drive" pot.

Here, calculate several steps for a 100k switch, like "no attenuation", -10dB, -20dB, etc.

http://homepages.tcp.co.uk/~nroberts/atten.html

### Aug 24, 2011 | **ChrioN** (2011-08-24T03:20:16+1200)
coolage. keep us updated!

### Aug 24, 2011 | **bernbrue** (2011-08-24T03:48:24+1200)
Thanks a lot for your explanation, Kingston,
I tried an Edcor XS1100 in 2:1 configuration as output tx and the results are fine so far, exact measurements will follow. I also replaced the russian tube with a NOS Valvo E88CC. E-Guitar goes straight into the DI input. I still have to change the 750/750 ohm voltage divider and find a suitable input tx. The peak modes could be more pronounced. Is the 100 uH inductor correct or would another value or configuration be better? In my prototype the output volume is regulated by a 100K pot after the E88CC. I know that it would be better to place is before the output valve, but this would mean cutting traces, which I would like to avoid. Any suggestions are very much appreciated.
regards
Bernd

### Aug 25, 2011 | **bernbrue** (2011-08-25T06:45:03+1200)
Hi,
I´ve updated the schematic in the first post. The overdrive switch has three steps now. As you can see, I really had to bring down a huge amount of gain coming from the EF86. In normal position, drive and output pot in 12 o´clock position, I have unity gain.  With drive pot turned full CW the 6as6 gently starts to distort, even in triode mode. Bias changes the colour of distortion. Overdrive switch in mid position gives you a quite rich distortion depending on drive pot position and chosen mode. Overdrive switch down, pentode or one of the peak modes, drive pot fully cranked up and you´re blown away ....................   Lead guitar sounds fantastic, sustain more than 15 seconds. The peak modes are working fine now (there was a grounding problem).  Sound clips not before Sunday.
regards
Bernd

### Aug 25, 2011 | **Kingston** (2011-08-25T06:50:36+1200)
bernbrue said:
			
		
	
	
		
		
			In my prototype the output volume is regulated by a 100K pot after the E88CC. I know that it would be better to place is before the output valve, but this would mean cutting traces, which I would like to avoid. Any suggestions are very much appreciated.
		
		Click to expand...
	

Having the output volume before the output stage is not automatically better. Now you have a chance to slightly overdrive that stage too, might as well leave it there since it's an overdrive unit at heart anyway. My preferred place in a plan like this would be a balanced 600-ohm T-attenuator after the output transformer. But then you have to make sure the trafo is beefy enough because clipping a transformer usually sounds plain bad, even in a unit like this.

### Aug 25, 2011 | **bernbrue** (2011-08-25T07:12:39+1200)
Hi Kingston,
thanks a lot for your input. I learned a lot from your "Drive1" project and was really motivated to try something similar, though your project is a totally different beast.  All the other "distortion similar to .... " threads were quite disappointing to read (people´s attitude and so on ...).  The more I was encouraged to do it myself.
kind regards
Bernd

### Aug 25, 2011 | **Kingston** (2011-08-25T08:01:42+1200)
These are the type of projects I like best. Glad to be of any use for you. There's just not enough controllable distortion out there.

Couple of additional points and questions.

What is the function of R8? Something to do with taming the pentode output? It seems awfully large, actually unnecessary, but I may have missed something.

R9 is possibly not needed. A parallel ECC88 stage like this is quite linear even when running with no feedback at all. 1M6 ohms of feedback is so very little - probably less than 1dB - that you could just as well remove it.

### Aug 25, 2011 | **volker** (2011-08-25T08:50:05+1200)
No, R8 and R9 work together to give negative feedback. So that sets it to roughly 13dB,
instead of open loop with probably something like 25-30dB.

Additionally to better linearity, it reduces the output impedance of the ECC88 stage.

Great project Bernd!

### Aug 25, 2011 | **bernbrue** (2011-08-25T08:54:47+1200)
Kingston said:
			
		
	
	
		
		
			What is the function of R8? Something to do with taming the pentode output? It seems awfully large, actually unnecessary, but I may have missed something.

R9 is possibly not needed. A parallel ECC88 stage like this is quite linear even when running with no feedback at all. 1M6 ohms of feedback is so very little - probably less than 1dB - that you could just as well remove it.
		
		Click to expand...
	

When this project started a few month ago, a friend of mine explained to me that the signal from the E88CCs anode is inverted to the grid. R9 sends this inverted signal back and then it is mixed with the signal comming from R8. A kind of inverting opamp. I think I leave it this way. I tried the circuit without R8, but the pentode´s output was almost overdriving the E88CC.  Simply too much gain for a line level distortion unit. By the way, a very nice setting is the triode mode with about 0,2 mA going through the cathode. My ears are pampered with very rich 2nd harmonics. I love it.
regards
Bernd

### Aug 25, 2011 | **tv** (2011-08-25T09:12:48+1200)
perhaps you could try 100K for R8 and cca. 470K for R9...

### Aug 26, 2011 | **bernbrue** (2011-08-26T05:58:19+1200)
Hi,
tested some input transformers today. The EF86 starts to distort in an ugly way when fed with line level. I tried various 10K/10K input tx, which resulted in unpleasant distortion. If I took input transformers with higher ratio (1:4) there would be only more input gain, So do I need a kind of pad before the EF86, or is the problem caused by an impedance mismatch? The DI input with guitar plugged works fine. I have to look at Jacobs G9 circuit for a solution.
regards
Bernd

### Aug 26, 2011 | **bernbrue** (2011-08-26T06:03:29+1200)
Aha !!!

### Aug 26, 2011 | **kepeb** (2011-08-26T07:01:18+1200)
go on...

### Aug 26, 2011 | **kepeb** (2011-08-26T07:06:51+1200)
the g9 input is 1:6.45 I would think this will still distort as you said earlier.
are you feeding the D.I. straight to the ef86?

congrats by the way, pioneering diy groundwork, thanks for sharing

### Aug 26, 2011 | **bernbrue** (2011-08-26T09:48:12+1200)
Hi,
updated the schematic (1st post)
regards
Bernd

### Aug 26, 2011 | **Kingston** (2011-08-26T10:20:25+1200)
The pad used in G9 might or might not be optimal with your input transformer. I don't know how much you have already "locked in" your front panel design, but the EF86 (or similar) high gain input stage would easily allow you to use this unit as a mic preamp with padded input vs. non-padded switch. Let's say you had a 1:5 - 1:10 or whatever high step up input transformer. Now you have a very flexible preamp. All you need is something like -30dB H- or U-pad before the input transformer and now you have a line level unit. See my Drive-1 design where I did exactly this with a switch.

to calculate your own optimal input pad:

http://www.nu9n.com/tpad-calculator.html

or here for a whole walkthrough:

http://www.uneeda-audio.com/pads/

### Aug 26, 2011 | **bernbrue** (2011-08-26T19:48:02+1200)
Hi Kingston,
I intend to use the Rude Tube exclusively as line level device. Since I already have a Redd47, I won´t need another one. Does the EF86 have to see a step up transformer (1:7 in original circuit) or would a 1:1 transformer with a corresponding pad network make the tube happy as well? A 1:7 transformer would add another 20 dB that I really do not need. For test purpose I took an Edcor 10K/10K, certainly not the best choice, but there are several Lundahls and Sowters in my box waiting to do their job.
regards
Bernd

### Aug 26, 2011 | **Kingston** (2011-08-26T20:20:30+1200)
10K/10K input is quite optimal. A high impedance line input when used with EF86 grids. Does nothing but balanced to unbalanced conversion and galvanic isolation, and the edcor is fine there. I've seen similar solutions recommended for LA2A for taming the very high input levels. Equivalent lundahls and sowters are very expensive.

### Aug 26, 2011 | **bernbrue** (2011-08-26T20:27:04+1200)
Kingston said:
			
		
	
	
		
		
			10K/10K input is quite optimal. A high impedance line input when used with EF86 grids. Does nothing but balanced to unbalanced conversion and galvanic isolation, and the edcor is fine there. I've seen similar solutions recommended for LA2A for taming the very high input levels. Equivalent lundahls and sowters are very expensive.
		
		Click to expand...
	

Hi Kingston,
thanks for verifying my plan. I have these Lundahls and Sowters in my transformer box. LL1521 (almost similar to the LL1540) will be my first choice. I´ll be back soon.
regards
Bernd

### Aug 29, 2011 | **bernbrue** (2011-08-29T01:46:24+1200)
Hi,
http://twin-x.com/groupdiy/displayimage.php?album=lastup&cat=0&pos=0

for download:

http://twin-x.com/groupdiy/albums/userpics/cv_normal_drive_overdrive.mp3

you are listening to a bad guitar player with a cheap guitar, recorded via DI, processed with "The Rude Tube". First you hear the untreated track, then the RT "normal setting", RT "drive setting" and finally RT "overdrive setting". There are anoying plops when switching through the different modes (Triode, Pentode, Peak 1-4). Is there a solution for this? Enjoy it!
regards
Bernd

### Aug 29, 2011 | **mich** (2011-08-29T06:49:24+1200)
Very nice work -
the dist. sounds good, but it would be nice to hear a drum track or piano or vox with a more subtle distortion setting.
as  guitar distortion tones are easy to get using just some fx pedals...
regarding the pops - 
if your switches are 'break before make" - wich i guess they are(?) - you could try a "make before break" switch 
so the second grid doesnt hang in the air while switching.
hope it makes sense..

### Aug 29, 2011 | **bernbrue** (2011-08-29T07:25:12+1200)
Hi,
the soundclip was only meant to be a demonstration, that "The Rude Tube" is extremely close to this:

http://www.youtube.com/watch?v=FjzMEH6-SFs

Thanks for the advice concerning the switches. I use ordinary 2x6 Lorlins. Is there a "make before brake" (shorting) version as well? Never thought about that.
regards
Bernd

### Aug 30, 2011 | **bernbrue** (2011-08-30T00:33:41+1200)
Hi,
I thought about the peak modes a while. Wouldn´t it be better in pentode mode to connect G2 through the decoupling cap (0,22uF) to cathode instead of to ground? I can imagine that the peak modes would profit by this. What do you think?
regards
Bernd

### Aug 31, 2011 | **bernbrue** (2011-08-31T02:20:34+1200)
ok, I continue my monologue .......
grid 2 to ground or to cathode makes no real difference. The overall frequency response is somewhat lacking in highs. I´m not shure about the 0,47uF cap in front of the 6AS6 tube. Could there be another reason for the strange frequency response?
regards
Bernd

### Aug 31, 2011 | **Kingston** (2011-08-31T22:03:26+1200)
bernbrue said:
			
		
	
	
		
		
			The overall frequency response is somewhat lacking in highs. I´m not shure about the 0,47uF cap in front of the 6AS6 tube. Could there be another reason for the strange frequency response?
		
		Click to expand...
	

The 0.47uF cap between V1 plate and V2 grid is only for DC removal. It only affects bass response, does nothing for high frequencies.

What do you mean lacking in highs? how much? is there a difference between balanced vs. unbalanced out?

And yes, make before break should fix those pops. In a project like this I would hesitate to use those plastic lorlins in the first place. Maybe try to find a better quality Elma or Grayhill 2x6 MBB rotary?

### Aug 31, 2011 | **ruffrecords** (2011-08-31T23:25:49+1200)
bernbrue said:
			
		
	
	
		
		
			There are anoying plops when switching through the different modes (Triode, Pentode, Peak 1-4). Is there a solution for this? Enjoy it!
regards
Bernd
		
		Click to expand...
	

For s1b try 4M7 resistor across each pair of contacts - this ensure all the caps are charged up to the same dc level.

Cheers

Ian

**Links/Attachments:**
- http://www.customtubeconsoles.com/
- https://mark3vtm.blogspot.co.uk/
- https://pmtubemixer.blogspot.com/
- http://www.eztubemixer.blogspot.co.uk/
- http://theworldin35mm.com/projectgallery/


---
## PAGE 2

### Sep 1, 2011 | **bernbrue** (2011-09-01T03:52:42+1200)
Hi,
thanks, Ian, for the advice with the 4M7 resistor. I´ll try the other Lorlins first and will solder in the resistors, if the plops are still there. Well, the high frequency roll off is quite strong, -7,5 dB starting from about 5KHz up to 10KHz. I tested it without I/O transformers. AFAIK I didn´t have this roll off before I removed the overall feedback loop. I have to check the EF86 cathode bypass section again, maybe there is a short when I solderd in the 500R trimmer. Here´s the original schematic for reference.  

http://www.sowter.co.uk/schematics/redd47.gif

I have to get rid of all those flying leads and crocodile clips ...
kind regards
Bernd

### Sep 1, 2011 | **Kingston** (2011-09-01T04:04:48+1200)
bernbrue said:
			
		
	
	
		
		
			Well, the high frequency roll off is quite strong, -7,5 dB starting from about 5KHz up to 10KHz. I tested it without I/O transformers.
		
		Click to expand...
	

How long is your unbalanced output testing cable? It might be that the circuit is not at all happy driving even this simple cable, and the cable capacitance is eating your high frequencies, just like happens often with guitars, stomps and amps.

Notice the very high 7:1 ratio of the original output transformer. That's the line driver basically. With something similar you could at least eliminate cable from the equation.

Also, in case you are worried you connected something wrong with the EF86, you could simplify it further and connect it as a triode. See NYD "two bottle" schematic for the (simple) wiring.

By the way, the 220nF cap right after the DI input is unnecessary since the input grid is not in some elevated potential. Unless maybe you are somehow worried you will input DC through the DI. But that should never happen.

### Sep 10, 2011 | **kepeb** (2011-09-10T08:54:38+1200)
any notable improvements since your final sir?

how is it working for you on vox /drums etc?

### Sep 10, 2011 | **Kingston** (2011-09-10T11:20:05+1200)
bernbrue, are you still struggling with the treble roll-off?

See here, your predicament almost exactly:

http://www.groupdiy.com/index.php?topic=44943.msg570724#msg570724

A good cure is setting that first pentode stage into a triode. You lose marginal gain, but you already have too much in the first place. Do it like NYD "two-bottle" front end. Perfectly compatible with EF86. 5879 is interchangeable with it, see below.

**Links/Attachments:**
- https://groupdiy.com/attachments/nyd-twobottle-mod-jpg.9346/

### Sep 10, 2011 | **bernbrue** (2011-09-10T20:23:18+1200)
Hi Kingston,
yes, that´s what I thought. Wiring the EF86 as triode could be a solution, but this would mean cutting traces, since my REDD is built on a pcb. What would happen, if I rebuilt the NFB loop? Would distortion, produced by the 6AS6 be obsolete? Is there another way of compensating the treble roll-off? Maybe by changing values in the cathode bypass section? Time is limited at the moment. Anyway, stay tuned.
regards
Bernd

### Sep 10, 2011 | **bernbrue** (2011-09-10T20:44:44+1200)
kepeb said:
			
		
	
	
		
		
			any notable improvements since your final sir?

how is it working for you on vox /drums etc?

		
		Click to expand...
	

A short summary:
the unit works as shown in the schematic. Results are more than convincing. 

Things to to:
- compensating the treble roll-off caused by removing the overall NFB.
- finding suitable I/O transformers
- recalculating input pad for line level

That´s it. l only have built one channel so far. Soundclips will come, when the second channel is built, everything is checked twice and confirmed.
regards
Bernd

### Sep 10, 2011 | **bernbrue** (2011-09-10T21:15:22+1200)
Hi,
wiring the EF86 as triode can be done without cutting traces. Just remove R3, solder a wire from G2 to EF86´s anode (at the bottom of R2). I´m going to try that. 
regards
Bernd

### Sep 11, 2011 | **bernbrue** (2011-09-11T03:20:40+1200)
bad news first:
- the treble roll-off is still there  
- the EF86 in triode mode can handle line level easily without pad network  

I´ve just phoned with my mate Reiner who suggested to test signal after each tube stage in order to find the reason for the treble roll off. I´ll do that soon.
regards
Bernd

### Sep 12, 2011 | **kepeb** (2011-09-12T01:10:15+1200)
yea depending on where the treble drops out...
 could it be the 3 parallel resistors at the input reducing the impedance?

### Sep 12, 2011 | **Kingston** (2011-09-12T01:24:55+1200)
bernbrue said:
			
		
	
	
		
		
			wiring the EF86 as triode can be done without cutting traces. Just remove R3, solder a wire from G2 to EF86´s anode (at the bottom of R2).
		
		Click to expand...
	

Also need remove C3 and that cathode-to-grid wire. Did you do that? It should look exactly like that two bottle front end pic above. Same pins too if I remember correctly.

### Sep 12, 2011 | **bernbrue** (2011-09-12T03:18:49+1200)
Hi,
treble roll off fixed! It was R9 at the ECC88 that wasn´t resoldered correctly. For running the EF86 in triode mode I removed C3 & R3 and tied grid 2 to anode. Cathode to grid 3 connection is left as it is. My assumption that the EF86 could handle line level more easily was wrong. I fed the EF86 with a few demo songs from my Roland JV1010, but the synth didn´t give out full line level. I did some measurements with RMAA. The unit is  linear when the gain pot in front of the 6AS6 is turned almost completely ccw and the output pot almost completely cw. I/O transformers are Sowter 3528 (1:1,5) and Edcor XS 1100 (2:1). Going to update the schematic soon.

I noticed, that the bias pot does´nt have that much effect on the sound with the load line shown in the schematic. I remember that the bias trick worked much better with a different load line of the 6AS6. I would like to have more current going through the cathode thus pronouncing the bias change and the peak modes. This would be the last change and I would really appreciate when someone helped me with the math behind it. 
kind regards
Bernd

### Sep 12, 2011 | **bernbrue** (2011-09-12T03:42:04+1200)
Hi,
since I resoldered R9, do I need another coupling cap before R8? HT from the ECC88 goes through R9 and R8 to the anode of 6AS6. We don´t want that, do we?
regards
Bernd

### Sep 16, 2011 | **bernbrue** (2011-09-16T20:07:16+1200)
A few observations with current setup:

EF86 in triode mode results in less gain thus less distortion from the 6AS6. There is still enough distortion, but it hasn´t got this overblasting character. I intend to rewire the EF86 as pentode.

The additional decoupling cap before the ECC88 is not really needed.

I´ll try to implement a suitable input pad before the input transformer in order to avoid the EF86 to distort.

The bias trick is not working as it should. Any suggestions concerning 6AS6 anode load line are very much appreciated.

Peak mode settings work fine with moderate bias and input gain settings. When the 6AS6 is totally overdriven, the effect is less obvious.

regards
Bernd

### Sep 18, 2011 | **bernbrue** (2011-09-18T20:27:25+1200)
Topic: The Rude Tube  (Read 2006 times), anybody out there ?

### Sep 18, 2011 | **Hank Dussen** (2011-09-18T20:42:09+1200)
I follow this threat very closely as I find it very interesting but am not experienced enough to contribute.
I'm sure there are other like me. Please keep it up!!

### Sep 18, 2011 | **bernbrue** (2011-09-18T20:53:10+1200)
Hank Dussen said:
			
		
	
	
		
		
			I follow this threat very closely as I find it very interesting but am not experienced enough to contribute.
I'm sure there are other like me. Please keep it up!!
		
		Click to expand...
	

Glad to see that there is a sign of life! I haven´t got that much experience either, I learned just by trying. I still haven´t got an electric shock. Keep fingers crossed.  ;D
regards
Bernd

### Sep 18, 2011 | **kepeb** (2011-09-18T23:29:55+1200)
agree with hank.
following closely.
I have almost offered my thoughts on certain things while following but am too inexperienced to offer any expert advice. most i can do is bump your thread again when it goes quiet 
for instance, i would of thought a cap between r8/c4 and r9 would have been a good idea but i cant back that up with much but assumption of what the circuit is doing.
and i also would have left in the cap on the DI for my own piece of mind even tho its probably superfluous. (it is possible to put dc in here by accident and also makes it safer imo)

I'd like to have a go at making your 'rude tube'  but will need some help with the power supply and the regulated high voltage.

not sure what to suggest with the bias...

### Sep 19, 2011 | **bernbrue** (2011-09-19T02:45:25+1200)
It´s not that difficult. If you want to built it PtP have a look at the PSU of the DAOC-Compressor that handles 3 tubes per channel quite easily. In the "Redd P2P thread" there are also a lot of details explained how the preamp works.  Otherwise check Guavetone´s Orange 86 version of the preamp (boards available), built it, remove the NFB loop (basicly leave out the gain switch), lift R8 and and insert the 6AS6 valve stage as shown in the schematic. I would really love to see someone else building the "Rude Tube" in order to share experience.
regards
Bernd

### Sep 19, 2011 | **Kingston** (2011-09-19T23:46:53+1200)
Can you reiterate the problem with the bias? I have a hard time following what the problem there is. Did it used to work? and then you changed what?

### Sep 20, 2011 | **bernbrue** (2011-09-20T03:08:39+1200)
Hi,
thanks for moving the thread to the Lab. Well, there is not really a problem with the bias, Maybe we should not worry about this too much and fix (improve) it later. 

Yesterday I played around with the prototype and realized, that the output pot behind the ECC88 changes the frequency response significantly (lowering output gain results in loss of high and low frequency). So there are two solutions: Implying the pot before the ECC88 or as Kingston suggested a 600 Ohm T Pad attenuator after the output transformer. The latter solution needs a transformer, that can handle the huge amount of gain without distortion. I´ll try to test the first idea and report back.

regards
Bernd

### Sep 20, 2011 | **bernbrue** (2011-09-20T08:29:34+1200)
Oh yeah, that´s much better. I installed decoupling cap and output pot right after the 6AS6 stage, so that it controls the signal going to the ECC88. 
Direct A/B comparison between signal going to the mixer and the signal feeding "The Rude Tube" in triode mode with unity gain are very promising. Fundamental bass response and very crisp highs.  Further measurements and schematic update will follow.
regards
Bernd

### Sep 21, 2011 | **bernbrue** (2011-09-21T01:21:35+1200)
schematic updated (1st post)
regards
Bernd

### Sep 22, 2011 | **bernbrue** (2011-09-22T06:15:59+1200)
The unit sounds excellent now. I really like what it does in triode mode. It could be described as fattening or sweetening, if you like. Fine so far, but now it gets difficult. Back to the bias "problem". I don´t know the technical terms for it, but I would like to bias the 6AS6 closer to the cut-off (cold biasing?) in order to produce a ‘harder’, more ‘crunchy’ sound only by changing the bias. The distortion I get now is just achieved by overdriving the 6AS6. I think it´s a kind of clipping on one side of the waveform. I need more bias voltage and less anode voltage. So I have to change the load line and take anode resistors with higher values. In short the tube´s working point is not optimal. Lowering anode voltage would also result in less gain, which is an advantage in this design, since there is almost too much gain coming from the 6AS6. I need help from the tube gurus.
regards
Bernd

### Sep 22, 2011 | **guavatone** (2011-09-22T07:10:58+1200)
bern, did you draw a loadline and go through the basics of setting a bias point?

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 22, 2011 | **bernbrue** (2011-09-22T07:15:31+1200)
not really, I took the anode resistors as seen in other circuits. I changed the values quite often to find an optimal working point but trial and error doesn´t always lead to good results. I´ve read a lot about calculating load lines, but musicians and math aren´t really good friends  ;D
regards
Bernd

### Sep 22, 2011 | **guavatone** (2011-09-22T07:25:21+1200)
Arg. The curves on this one are bizarre too.  Hmm.  I can try to take a look but it may take some time.

Most curves slope up.  this baby is funky:
http://www.mif.pg.gda.pl/homepages/frank/sheets/009/5/5725.pdf

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 22, 2011 | **bernbrue** (2011-09-22T07:38:58+1200)
Yeah, really funky. I´ve studied all these curves in the data sheet and I didn´t manage to calculate a reasonable value for the anode resistors. I´ve read somewhere that the small signal pentodes like to see fairly large anode resistors. I realized in a former setup that the tube behaves nice in the 60V area. 
regards
Bernd

### Sep 22, 2011 | **guavatone** (2011-09-22T08:40:10+1200)
I would try 3 possible load lines:

1.  With the Supple at 170VDC try to bias Anode at 7mA with a 24K Ra.  Bias the Kathode to -2V with Rk at 280R

2.  Use Ra=16K and bias K at -1.5V with Rk=240R

3.  Bring the voltage down by raising the 50K resistor to get 150V.....  I will try to calculate values later.

It looks like it's a comparably low volt high current tube.  And running at a lower current with the large 47K Ra will not allow the signal to swing, because it wants to be biased at the -3V Kathode bias

**Links/Attachments:**
- https://groupdiy.com/attachments/6au6-loadlines-png.9548/
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 22, 2011 | **guavatone** (2011-09-22T09:10:41+1200)
Also check this out:

http://www.valvewizard.co.uk/
click on pentodes

The load lone should go through the knee of the curve and hit the curve somewhat halfway between 0V and 170V on the bottom line.

I have been looking at triode curves lately and forgot that pentodes are curved like this.  Why did you choose this input tube?

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 22, 2011 | **guavatone** (2011-09-22T10:09:16+1200)
Now for the screen calculation:
Plate to screen(g2) ratio should be 5.2/3.5 or close to 1.5.  According to merlin's calcs, the screen resistor should be about 85k, try 91K here, in scenario #1 wit a 24K Ra.

OK try this:

change 139K resistor to 91K
change 47K resistor to 24K
change the 1K5 resistor to 280R and use a 100uF 16V cap to bypass the low end.
-I recalculated with screen at 2.8Amps and operating point at 4.2Amps

If any gurus see this and I am totally wrong, please do tell ;-)

phew....I need more excel calcs to make this easier

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0


---
## PAGE 3

### Sep 22, 2011 | **bernbrue** (2011-09-22T18:44:13+1200)
Thanks a lot for your calculation,Guavatone,  
just to clarify, the 6AS6 is the second tube stage, not the input tube (EF86 -> 6AS6 -> E88CC) . The 1K5 resistor is just there to prevent the meter to peg to the right, since it is a 1mA meter only. The 10K pot is supposed to be a variable bias resistor. I´m not shure, but your values look like the 6AS6 to work as a linear class A amplifier. Infact, in this context it is meant to work as a distortion tube. I´ll give it a try anyway. The valve wizard site is fantastic and the pentode curves shown there were actually those I had in mind, especially those where the screen voltage (G2) is lowered to 70V or even 30V ('squashed down effect`). 
regards
Bernd

### Sep 23, 2011 | **flaheu** (2011-09-23T02:11:58+1200)
Hey Bernbrue,

The amount of work you did is amazing  
I'm following the thread very closely, and of course I can not myself be a big help, because I'm far from a guru  :-[
Any chance to hear some samples ?
I'm sure it should awake people overhere   People believe with their ears !

### Sep 23, 2011 | **bernbrue** (2011-09-23T02:46:20+1200)
1st updated (link to audio sample)
regards
Bernd

### Sep 23, 2011 | **ytsestef** (2011-09-23T03:46:42+1200)
This should be fun. Maybe if it gets documented i'll build one mono REDD47 (which has always been in my plans) and one stereo RudeTube.
Thanks berbrue!

### Sep 23, 2011 | **guavatone** (2011-09-23T05:28:40+1200)
Have you tried this in place of the EF86?  The cool thing about merlin at valve wizard (get his book) is that he talks about gains stages for more musical purposes.  So you may even want to take the load line below the knee for more distortion.  

Actually, try the resistors I suggested.  But change the screen g2 resistor to a pot.  This will make the curves variable.
... maybe finally ending up with 6 values u like, then using a 6 position switch... or maybe 12 values and and 12P switch.
a 100K-250K linear pot should do the trick.

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 23, 2011 | **guavatone** (2011-09-23T05:32:34+1200)
I am sure you know this., but by adding this tube stage you are flipping the polarity of the signal.

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 23, 2011 | **bernbrue** (2011-09-23T05:48:48+1200)
Hi,
yes, I realized this when I measured the unit with RMAA. This afternoon I tested various G2 resistance values with a pot. Well, this intensified compression effects, which I already had with my values. I´ll give your values a try and see how the unit behaves. I´ve the frontpanel already made (see first post), so another switch won´t be possible. Thanks a lot for your input.
regards
Bernd

### Sep 24, 2011 | **bernbrue** (2011-09-24T06:06:33+1200)
Hi,
I tested the values Guavatone suggested. 27K for anode and 100K for grid 2. Well, soundwise there is a slight difference but these settings do not produce "bias clipping". Would anyone have a closer look at the tutorial videos in order to recapitulate what I mean. 

http://www.youtube.com/watch?v=FjzMEH6-SFs

There are two things I do not really understand. How can a cathode be made negative (-2V), is the cathode resistor achieving this? I´m not shure about the 1K resistor in series with grid 1. I saw this in another tube circuit but do not really understand what it does. Sorry for the noob questions. I´m just on a beginners level, but willing to learn.
regards
Bernd

### Sep 24, 2011 | **guavatone** (2011-09-24T10:36:55+1200)
the 1K is just a grid stopper.  Doing nothing really in most cases. 

Ok u are trying to get a Vulture!  I want one too.
It sounds like they are getting odd harmonic dist even harmonic dist or both.

I highly recommend merlin's book since he talks of pentode's odd/even harmonics (designing tube preamps for guitar and bass)  He wrights in a nice combo of practical/musical terms and technical as well.

He dissects the EF 86 setup.

()= in parenthesis  are estimates for the 6AS6 tube values - which may be too high,
you also need to be sure it's biased "correctly" and the screen resistor is correct,
which is why I suggested a temporary pot in place of 139K.
both odd and even harmonic dist,:  Ra=100K (33-47K) biased at -2.5K
For symmetrical  Odd Harmonics: he says Ra=47K (maybe 27K)
For symmetrical even: he says Ra=22K (10K or less)

Then try a 500K pot form the the .22uF cap to ground for compression

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 24, 2011 | **bernbrue** (2011-09-24T20:01:50+1200)
guavatone said:
			
		
	
	
		
		
			Ok u are trying to get a Vulture!  I want one too.
		
		Click to expand...
	

  I thought this was quite obvious. It starts to clip/distort only by applying bias and the overdrive switch is not even engaged. "The Rude Tube" doesn´t do that. Though, when overdrive engaged the bias changes the colour of distortion. Is there another way of achieving distortion besides biasing and overdriving the 6AS6? Maybe a cap in parallel to grid 1 and ground? My unit easily distorts when playing powerchords for example, single notes from a bass for example do not distort the way it is shown in the tutorial video. I´m quite satisfied with the results so far, but the last kick hasn´t been achieved yet.

Is the decoupling cap between 2nd and third valve stage really needed? 
regards
Bernd

### Sep 27, 2011 | **bernbrue** (2011-09-27T04:45:01+1300)
Hi,
I changed the load line to 100K for anode and 330K for grid 2. With this loadline there is exactly 1mA going through the cathode so that the 1K5 resitor taming the meter became obsolete. Now only the 10K pot is changing the bias. Fine so far. At the weekend I tried various things to increase distortion and emphasize the peak modes. When applying more current to the cathode the peak filters really start to resonant. Would it be allright to tie grid 2 directly to cathode instead of to ground via coupling cap ? (See schematic attached).
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/attachments/cv-g2tocathode-jpg.9622/

### Sep 27, 2011 | **bernbrue** (2011-09-27T08:19:34+1300)
That was a bad idea. This loadline also reduces the peak mode effect in such a way that it is almost inaudible. I´m stuck .....

### Sep 27, 2011 | **guavatone** (2011-09-27T09:43:16+1300)
Yeah.  That high loadline will be bad.  I am very curious if the Anode resistor being very low like between 1k-5k will help you get some nice distortion.

By the way, what are you trying to accomplish at this point?  More symmetrical clipping?

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 28, 2011 | **bernbrue** (2011-09-28T01:15:22+1300)
I would like to have a more resonant peak effect and a more "biting" distortion, whatever that means. The variable bias is supposed to produce clipping, but the effect in my unit is too subtle for me. It could do better. G3 concerns me a little bit. I fed signal from various points of the preamp into G3. Well, distortion changes a little bit, but it doesn´t convince me, especially because it isn´t not dynamic, in other words it´s a permanent distortion that is not controlable via gain pot. Yes, Guavatone, you´re right. I had a loadline with 1K5 and 5K6 resistors which worked much better. I´m going to restore it. Are there any other "tricks" to achieve an improvement? Any contribution is very much appreciated.
regards
Bernd

### Sep 28, 2011 | **guavatone** (2011-09-28T05:34:18+1300)
It would be great to hear a sample.  I am very curious of changing the EF86 so that the gain is higher and slams the 6As6
harder to overdrive it more.  Something like the Vox's early use of the EF86 which Merlin warns against in his book.

So try this.

before, I hope you are using a winged C or cheap EF86 you don't mind loosing.....

1. Bypass R7 the 50K res to feed the EF86 with 290V, and listen, adjusting drive
.... by the way, I am concerned about the drive section.  I would just use a 1M pot... at least to see what a higher gain EF86 does.

2.  Play around with R2=220K, R3=1M, R4=2.2K

3. If it's too much replace r7 to  be 22K

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 28, 2011 | **bernbrue** (2011-09-28T19:38:06+1300)
Hi Guavatone,
10K and 39K are great load line settings for the 6AS6. I tried them yesterday. I had to tame the meter with a 2K5 resitor and this actually let the peak modes start to resonant in a pleasant way. I´ll test a resistor between inductor and ground.

Distortion: I think the values for EF86 are quite "conservative". I´d like to push it a little bit further. Using an 1M pot for the drive input section might be a good idea. 
I´ll be back soon.
regards
Bernd

### Sep 28, 2011 | **bernbrue** (2011-09-28T23:46:49+1300)
guavatone said:
			
		
	
	
		
		
			It would be great to hear a sample.  I am very curious of changing the EF86 so that the gain is higher and slams the 6As6
harder to overdrive it more.  Something like the Vox's early use of the EF86 which Merlin warns against in his book.

So try this.

before, I hope you are using a winged C or cheap EF86 you don't mind loosing.....

1. Bypass R7 the 50K res to feed the EF86 with 290V, and listen, adjusting drive
.... by the way, I am concerned about the drive section.  I would just use a 1M pot... at least to see what a higher gain EF86 does.

2.  Play around with R2=220K, R3=1M, R4=2.2K

3. If it's too much replace r7 to  be 22K
		
		Click to expand...
	

Ok, this would also change H.T. for the 6AS6 and its loadline. I´ll try a 1Meg pot for the drive section first. I had a look at the EF86 datasheet and found various values for Ra and Rg. With the REDD stock setting amplification factor of the EF86 is quite low (for less microphonic, I suppose). 
regards
Bernd

### Sep 30, 2011 | **bernbrue** (2011-09-30T05:54:45+1300)
OK, now it sounds as I like it.

I lowered R7 to 20K
changed R4 to 2K8
changed drive pot to 1M and pad in front of the pot to 3x 330K
changed 6AS6 loadline to 100K and 330K
rewired Edcor XS1100 to 4:1

That´s the final version  
schematic updated (1st post)
regards
Bernd

### Sep 30, 2011 | **guavatone** (2011-09-30T06:51:43+1300)
Cool.  Is the sample on page one new?  You must be sick of messing around.  I would be 

Or, Does it sound good?  Live the CV?

Are you using half of the E88cc  for each channel like CV?

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 30, 2011 | **bernbrue** (2011-09-30T07:33:05+1300)
Yes, I´m really sick of messing around. You should see the board underneath, a mess! I´ll do the second channel and record some audio samples. Well, it sounds "ruuuuuuuuuuude". ;D  Each channel has a dedicated output tube (both triodes in parallel). If anyone ever wants to do a pcb for this, I´m the first who wants one.

Here a kind of step by step guide:
- built a REDD/Orange preamp (stock, except the changed resistor values R4 and R7)
- leave out the NFB loop (leave out the gain switch)
- lift one side of R8 (330K) 
- built the distortion valve stage on veroboard and insert it between EF86 and ECC88.
- a few pots and meters here and there, that´s it

regards
Bernd

### Sep 30, 2011 | **tommypiper** (2011-09-30T07:35:40+1300)
Your audio file link is broken.

I get a blank page, "Safari can’t open the specified address."

### Sep 30, 2011 | **guavatone** (2011-09-30T07:43:39+1300)
I may be interested.  It may take awhile to get to it.

It would be fairly easy to mod the Orange 86 by plopping a tube in the back panel

I am listening to the youtube video.  Sis you take their sample or did you just play a similar riff?

What are you using for the inductor/choke?

Oh, did you just flip polarity at the output, since the signal's polarity is reversed by the 6AS6?

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 30, 2011 | **bernbrue** (2011-09-30T07:54:03+1300)
Attached a pdf file with the schematic. No, I didn´t take their audio file, I just played a similar riff. Concerning inductors I had some leftovers from my gyraf pultec build. Digikey part number TK4425-ND. 
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/books/9667/read

### Sep 30, 2011 | **bernbrue** (2011-09-30T09:21:52+1300)
guavatone said:
			
		
	
	
		
		
			Oh, did you just flip polarity at the output, since the signal's polarity is reversed by the 6AS6?
		
		Click to expand...
	

Ah, almost forgot about this. I have to do detailed measurements. I would probably flip the ouput.
regards
Bernd

### Sep 30, 2011 | **guavatone** (2011-09-30T11:38:02+1300)
Yes.  Just flip the Output Transformer secondary.

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Sep 30, 2011 | **EEMO1** (2011-09-30T20:47:28+1300)
NICE WORK!!!

### Sep 30, 2011 | **leadbreath** (2011-09-30T23:01:48+1300)
you sir are a genius!!!!!!!!

### Oct 1, 2011 | **bernbrue** (2011-10-01T03:42:01+1300)
When kids play with their new toy  ;D   
Attention: loud!!!!!!!!

http://www.twin-x.com/groupdiy/albums/userpics/rude_tube_demo_2.mp3

### Oct 1, 2011 | **bernbrue** (2011-10-01T04:48:23+1300)
Just a guess, but possibly the sqash modes are realized by reducing H.T. to G2. So you´ve got peak mode with and sqash modes without applying bias. Not tested !!

**Links/Attachments:**
- https://groupdiy.com/attachments/cv-sqash-modes-jpg.9676/

### Oct 1, 2011 | **tommypiper** (2011-10-01T05:05:39+1300)
bernbrue said:
			
		
	
	
		
		
			When kids play with their new toy  ;D   
Attention: loud!!!!!!!!

http://www.twin-x.com/groupdiy/albums/userpics/rude_tube_demo_2.mp3
		
		Click to expand...
	

Link still broken.


---
## PAGE 4

### Oct 1, 2011 | **bernbrue** (2011-10-01T05:09:16+1300)
tommypiper said:
			
		
	
	
		
		
			

	
		
			
				bernbrue said:
			
		
	
	
		
		
			When kids play with their new toy  ;D   
Attention: loud!!!!!!!!

http://www.twin-x.com/groupdiy/albums/userpics/rude_tube_demo_2.mp3
		
		Click to expand...
	

Link still broken.
		
		Click to expand...
	

Works fine here. Did you try right click and "save as" ?
regards
Bernd

### Oct 1, 2011 | **Hank Dussen** (2011-10-01T11:51:47+1300)
Just curious: what does the meter actually show? Compression? Amount of distortion?

### Oct 1, 2011 | **mylesgm** (2011-10-01T12:43:55+1300)
Sounds pretty cool!  I've been reading with interest...

### Oct 1, 2011 | **bernbrue** (2011-10-01T20:13:06+1300)
Hank Dussen said:
			
		
	
	
		
		
			Just curious: what does the meter actually show? Compression? Amount of distortion?
		
		Click to expand...
	

The meter shows the current going through the cathode of the 6AS6. When the 6AS6 is totally overdriven the meter starts to twist according to the input signal.
regards
Bernd

### Oct 15, 2011 | **bernbrue** (2011-10-15T02:03:29+1300)
Hi,
schematic updated (see first post)
I did some fine tuning. Changes made in EF86 loadline and output section of the 6AS6. Now it works like a charm. The cut off frequency of the LPF should be checked and also its position. I put it after the 6AS6 valve stage. Change values to taste.
regards
Bernd

### Oct 15, 2011 | **leadbreath** (2011-10-15T04:13:10+1300)
sounds really good!!

i think i will knock one of these out.
i cant seem seem to find the sowter 3528 transformer on their website?
where did u get this transformer??

### Oct 15, 2011 | **bernbrue** (2011-10-15T05:08:13+1300)
Hi,
you don´t exactly need  that type of input transformer. Any 1:1 transformer should work. Choose to your taste.
regards
Bernd

### Oct 16, 2011 | **bernbrue** (2011-10-16T21:56:31+1300)
Hi,
I always wondered how 10 different functions (Triode, Pentode, 5 peak and 3 sqash modes) can be realized with a simple 1x12 Lorlin. Would anyone have a look at the schematic attached and check whether this switch arrangement could work? There are still 6 further positions left for experiments. The sqash modes seem to be realized with almost starving G2 voltage which could be realized with a huge resistor in front of G2. 
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/attachments/peak-modes-with-g2-jpg.9926/

### Oct 16, 2011 | **mad.ax** (2011-10-16T23:37:40+1300)
Given that G2 is permanently wired to the cathode, I wonder if we can still call it a penthode...? Looks more like a tetrode to me 

What if you want to starve G2 (squash mode) AND have a peak in the same time? That's achievable with a separate switch for squash...

Axel

### Oct 17, 2011 | **bernbrue** (2011-10-17T01:42:27+1300)
mad.ax said:
			
		
	
	
		
		
			Given that G2 is permanently wired to the cathode, I wonder if we can still call it a penthode...? Looks more like a tetrode to me 

What if you want to starve G2 (squash mode) AND have a peak in the same time? That's achievable with a separate switch for squash...

Axel
		
		Click to expand...
	

G3 is wired to cathode, G2 is wired as penthode.
regards
Bernd

### Oct 17, 2011 | **mad.ax** (2011-10-17T04:37:18+1300)
Oooops! How many decades will I keep doing the same ole mistake of confusing screen2 and G2? Silly, silly me! ;D

Your right of course, screen2, that is G3 is tied to the cathode.
Which gives us a cathode/G3, a grid, a screen grid, and a plate. So 4 electrodes, hence me calling it a tetrode.

Axel

### Nov 3, 2011 | **mikeyB** (2011-11-03T14:20:47+1300)
Brilliant work Bernd ;D - do you get any loud popping when changing the triode/pentode settings? Have you experimented with seperating the 2 parts of the switch? - ie) Different lc settings in triode mode - if this is even  possible??

### Nov 3, 2011 | **bernbrue** (2011-11-03T21:24:49+1300)
Hi,
there is only a plop when changing from triode to pentode mode. Changing between different PK modes doesn´t cause any plops. I´ll fix this with a single 4M7 resitor for triode/pentode switching. We need an MBB Lorlin (make before break) here to avoid plops, though. Different LC setting in triode mode should be possible. I still haven´t found a solution for the pentode 2 mode which gives you interesting gating effects. This mode is realized by significantly reducing H.T. and feeding G3 with a constant current (preferably +4V) But how to make it switchable? I´m working on the 2nd channel right now, but time is limited at the moment. Soundwise it´s really versatile, from fattening to brutal. You´ll like it. I´ll keep you updated.
regards
Bernd

### Nov 12, 2011 | **JayDubrek** (2011-11-12T09:08:16+1300)
Hi...just have a couple of questions- I take it you've steered away from using the original REDD47 power supply being as your circuit operates from 290V? Earlier you referred to the DAOC supply- is this what you used? Also I've had another skim through the thread and can't find the resistor values used on SW1a?
Cheers
Jay

### Nov 12, 2011 | **bernbrue** (2011-11-12T10:04:47+1300)
Hi Jay,
here is everything you need to build a REDD. And yes, my PSU is very similar to the D-AOC PSU. 

http://www.groupdiy.com/index.php?topic=33424.0

Build the 6AS6 tube stage on veroboard and insert it before R8. There are a few changes and modification, but mainly concerning resistor values. You don´t need any resistors at SWa, they were just an idea to realize the squash modes. Leave them out. 
regards
Bernd

### Nov 12, 2011 | **mikeyB** (2011-11-12T10:47:51+1300)
bernbrue said:
			
		
	
	
		
		
			Hi,
there is only a plop when changing from triode to pentode mode. Changing between different PK modes doesn´t cause any plops. I´ll fix this with a single 4M7 resitor for triode/pentode switching. We need an MBB Lorlin (make before break) here to avoid plops, though. Different LC setting in triode mode should be possible. I still haven´t found a solution for the pentode 2 mode which gives you interesting gating effects. This mode is realized by significantly reducing H.T. and feeding G3 with a constant current (preferably +4V) But how to make it switchable? I´m working on the 2nd channel right now, but time is limited at the moment. Soundwise it´s really versatile, from fattening to brutal. You´ll like it. I´ll keep you updated.
regards
Bernd
		
		Click to expand...
	

Bernd - where goes the 4M7 resistor? - is it from HT to switch pole?
Also - sketch me the modes you want and i'll come up with a solution
Mike
just been looking at the squish on the orange project - is this how you want to implement (with the 500k pot)or can you sketch how you'd do a constant current source?

### Nov 12, 2011 | **JayDubrek** (2011-11-12T12:15:53+1300)
I'm already part way through building a PTP REDD47 using the original supply with OA2 tubes etc...thinking I may try a PTP version of your design once I've cleared a couple of projects up so thanks for the info...
Have you used the Guavatone PCB as a starting point with this then?
Jay

### Nov 12, 2011 | **bernbrue** (2011-11-12T22:15:48+1300)
mikeyB said:
			
		
	
	
		
		
			Bernd - where goes the 4M7 resistor? - is it from HT to switch pole?
		
		Click to expand...
	

Hi,
there is only a plop between Triode and Pentode Mode. Have a look at the attached schematic and then it gets clear where to put the 4M7 resistor. For my built I just wanted to realize Triode, Pentode and 4 Peak Modes. Since this project is open, it´s to everyone´s own which modes to imply. I´m happy about a vivid discussion. I use a self etched pcb of the REDD that was floating around here a few years ago. I got it from a friend who etched one off for me. The Orange 86 pcbs are the way to go here. I can imagine that Guavetone is already working on a pcb for the 6AS6 tube stage, though it is not that difficult to realize on veroboard.
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/attachments/matchless-ef86-channel-gif.10412/

### Nov 13, 2011 | **bernbrue** (2011-11-13T01:18:18+1300)
updated schematic (see first post)
regards
Bernd

### Nov 13, 2011 | **JayDubrek** (2011-11-13T01:35:48+1300)
Not had time to look at the Orange86 circuit yet but I do remember there's a 'squish' point on the PCB...does your circuit simply slot in here?
Jay

### Nov 13, 2011 | **bernbrue** (2011-11-13T01:45:58+1300)
no, my circuit (only the 6AS6 stage) is just inserted before R8 of the Orange 86. The mic preamp valve stages are EF86 -> ECC88 whereas the Rude Tube valve stages are EF86 -> 6AS6 -> ECC88. You only have to change 3 resistor values from the Orange 86 build and drop in my 6AS6 stage. You don´t need the suggested Cinemag/Sowter/Edcor mic transformer here, since the Rude Tube only runs line levels. That´s it.
regards
Bernd

### Nov 13, 2011 | **JayDubrek** (2011-11-13T02:17:11+1300)
I see! Thanks....I'll have a proper look at this early next week with a view to having a go at building it...
Jay

### Nov 18, 2011 | **bernbrue** (2011-11-18T05:21:10+1300)
Hi,
I did some measurements with RMAA. Frequency response (from 40 Hz to 15 kHz), dB +1.44, -1.84, Noise level, dB (A) -93.1. Quite good for a prototype. I changed the output pot of the 2nd valve stage to 50K. Schematic updated.
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/attachments/rude-tube-frequency-response-jpg.10508/

### Nov 18, 2011 | **bernbrue** (2011-11-18T08:37:42+1300)
Someone wanted to hear distorted drums. The audio sample starts with different peak modes and ends with switching between some ridiculous distortion settings and bypass.
Enjoy it (link in the first post)
Bernd

### Dec 12, 2011 | **drask** (2011-12-12T04:19:28+1300)
Hello,

I'm really interest for build one.
The rude tube work perfectly? 

Thank you

### Dec 12, 2011 | **bernbrue** (2011-12-12T04:32:10+1300)
Hi,
did you listen to the audio demos? When your ears liked what they´ve heard then build it.  ;D Yes, it works perfectly.
regards
Bernd

### Dec 12, 2011 | **drask** (2011-12-12T04:37:38+1300)
Yes, good sound.
I try to build One so  
Thank you

### Dec 31, 2011 | **bernbrue** (2011-12-31T00:23:27+1300)
2nd channel works as well. I have to make the wiring neat.  
regards
Bernd

### Dec 31, 2011 | **bernbrue** (2011-12-31T07:51:28+1300)
ready to rack.  (pictures in the first post)
regards
Bernd

### Dec 31, 2011 | **[silent:arts]** (2011-12-31T09:01:52+1300)
congrats my friend!


---
## PAGE 5

### Dec 31, 2011 | **bernbrue** (2011-12-31T22:11:58+1300)
[silent:arts] said:
			
		
	
	
		
		
			congrats my friend!
		
		Click to expand...
	

thanks a lot, Volker! Happy new year!
regards
Bernd

### Jan 24, 2012 | **mikeyB** (2012-01-24T16:17:39+1300)
ruffrecords said:
			
		
	
	
		
		
			

	
		
			
				bernbrue said:
			
		
	
	
		
		
			There are anoying plops when switching through the different modes (Triode, Pentode, Peak 1-4). Is there a solution for this? Enjoy it!
regards
Bernd
		
		Click to expand...
	

For s1b try 4M7 resistor across each pair of contacts - this ensure all the caps are charged up to the same dc level.

Cheers

Ian

Trying to implement this on a mic stage EF86 on a lomo pre but still got the plops!
 Does this depend on the switch type - should it be a MBB (make before break) shorting type?
I`m using toggle so this will be BBM - this wil mean the pole will momenterally float -so should i go 4m7 from pole to each way? will this work or should i use rotary MBB?

thanks

mikeyb
		
		Click to expand...

### Jan 24, 2012 | **bernbrue** (2012-01-24T19:57:59+1300)
Hi,
I used MBB (make before break) lorlins and with these I only get a slight plop when switching between Triode & Pentode Modes. With all other modes there is no noise at all. I think there is a pcb on it´s way ... 
regards
Bernd

### Jan 24, 2012 | **Hank Dussen** (2012-01-24T20:52:31+1300)
bernbrue said:
			
		
	
	
		
		
			Hi,
I used MBB (make before break) lorlins and with these I only get a slight plop when switching between Triode & Pentode Modes. With all other modes there is no noise at all. I think there is a pcb on it´s way ... 
regards
Bernd
		
		Click to expand...
	

Great!

### Jan 25, 2012 | **mikeyB** (2012-01-25T05:54:15+1300)
bernbrue said:
			
		
	
	
		
		
			Hi,
I used MBB (make before break) lorlins and with these I only get a slight plop when switching between Triode & Pentode Modes. With all other modes there is no noise at all. I think there is a pcb on it´s way ... 
regards
Bernd
		
		Click to expand...
	

Thanks Bernd - i will investigate!

MikeyB

### Jan 26, 2012 | **ChrioN** (2012-01-26T18:26:33+1300)
I've never gotten distortion by fiddeling with the bias resistor in a couple of other circuits. All with triodes.
Is there anything unique or special about the 6as6 tube or it suroundings? 
One more question!   Whats the guesstimate max db gain coming from the redd to the 6as6?

### Jan 26, 2012 | **bernbrue** (2012-01-26T20:25:22+1300)
Hi,
the bias pot changes both, gain in normal mode and colour of distortion in overdrive mode. With almost no bias applied there is a gentle, kind of starving distortion which is very rich in pentode mode with lots of drive. Especially in peak mode the EQ effect is more pronounced the more bias is set (the more current is flowing through the cathode). In these modes the bias pot functions as a kind of Q control. 

Distortion is mainly achieved by overdriving the 6AS6. It´s an ordinary miniature pentode like a few other quite similar tubes, the 6AU6 and 6AK5  for example, that I´m going to test in this environment. E80F as substitute for the EF86 and also the E188CC as sub for the E88CC are going to be tested soon as well. I also found a solution to implement the Squish mode, though we need another toggle switch for this. It would also be quite nice to provide a relais switching the 6AS6 in and out of the circuit (aka dirty/clean switch), because even without overdriving the 6AS6 the total harmonic distortion is quite high. I wouldn´t call it "clean".

My guess is that the overall gain is around 20dB or so. All in all it´s a really amazing and versatile tube DI, tubalizer, crunch & distortion box for all kind of audio sources. A nice toy for all audio engineers to play with  
regards
Bernd

### Jan 27, 2012 | **leadbreath** (2012-01-27T03:21:26+1300)
i think the 6as6 bypass switch is a good idea.
i cant wait to knock one of these together!!

thanks for the good work bernd
mick

### Jan 27, 2012 | **bernbrue** (2012-01-27T08:27:24+1300)
Here we go

http://www.groupdiy.com/index.php?topic=47485.0
 
 

regards
Bernd

### Jan 30, 2012 | **bernbrue** (2012-01-30T09:20:18+1300)
Hi,
I´ve updated the 1st post: schematic redrawn for pcb design (pdf)
stay tuned
regards
Bernd

### Feb 2, 2012 | **bernbrue** (2012-02-02T04:56:22+1300)
Hah, I´ve never thought that this could happen to me. Well, I took the Rude boy out of the rack again and did some measurements. I had always very high THD figures and knew there must be something wrong. It was the input transformer that wasn´t hooked up correctly. I had neither any data of the Sowter nor any colour code to correctly identify primary/secondary side of the transformer. So I measured it out and finally made it work correctly. Now I´ve got very accurate frequency response and for a distortion box quite good THD figures. So for line level operation we don´t need a pad in front of the input transformer. Anyway, Drask put it on his "to do list" for the pcb. In case someone wants to use a microphone input transformer, we´re going to provide an optional, switchable input pad on the pcb.
regards
Bernd

### Feb 10, 2012 | **drask** (2012-02-10T11:40:01+1300)
First pics on the new prototype 

	

​

**Links/Attachments:**
- http://www.hostingpics.net/viewer.php?id=416245IMG0067.jpg

### Feb 11, 2012 | **bernbrue** (2012-02-11T00:45:54+1300)
Hi Jerome,
that looks fine. Well done!
regards
Bernd

### Feb 11, 2012 | **alexc** (2012-02-11T17:52:28+1300)
Very interesting project indeed! 

Looking forward to hearing the results of all of Bernnbrue's and now Drask's hard work   
And building on Guavatone's fab orange86 implementation too.

Thanks guys for these fine developments. 
We are lucky to have such contributions to the group.

Here's a pic of my messy proto :

- a red47 style eq/gain stage with a baxandall-ish style 3band eq (Anglefire actually) and 6as6 tube instead of the ef86 - stuck i the middle of this channel strip
 
Still foolin' 'bout with this part - sort of works with eq controls basically doing what's expected and some (un!) controlled distortion from the 6as6 gain make up stage. 

Regulated, variable screen voltage variation and  variable regulated CV to the 3rd leg of this interesting and (if I may say) cantankerous tube.

A long way from being ready! but very instructive on pentodes, which I knew very little about..

The big box around it is all working fine and very quiet - an Guavatone Orange 86 pre with DI  then an Analag/Silent Arts poorman 660 limiter.  This guy has 10 transformers.

Because I can! Don;t need a reason. :

Wot a mess! But will eventually be great (or near approximation)

So these guys's work will be a godsend  for the other, *tidier* seperate units I'm doin 

Cheers

**Links/Attachments:**
- https://groupdiy.com/attachments/6as6-pre-jpg.11870/

### Feb 13, 2012 | **bernbrue** (2012-02-13T08:06:22+1300)
Hi Alexc,
thats insane, I´ve seen a few of your monster channelstrip builts, this one is the most impressive, whow. Yes, indeed, the 6as6 is a very interesting tube. What is your impression concerning grid 3? I didn´t really know what to do with it and connected it to cathode since I couldn´t hear any difference when connecting elsewhere. Would you explain what exactly you did with grid3, please, and what  the sonic differences are? I´m going to tinker around with this tube once again to see what else it can do.
regards
Bernd

### Feb 13, 2012 | **alexc** (2012-02-13T13:37:25+1300)
Thanks and yes it is! Another pic of the innards where it will sit is attached.

My proto is a little different - having 3 band eq which sit in a feedback loop of the 6as6 tube fed by a  traffo (a cheaper 600:600 which will get a little fur being driven with quite high level, by the output of the orange86 pre module)

After the eq are some controls (hopefully!) driving the 6as6 tube's triode/pentode mode, cathode bias voltage, additional control voltage and output level to another AU7 driver stage and edcor 15K:600 output traffo. 

Finally that's connected to the poorman 660 with edcors and on to the outside world ???
The orange86 input module has switchable HiZ DI, line and mic inputs with utc 08 and a haufe as well. The eq and limiter each have relay bypassing.

The Analag/Silent Arts  PSU with Edcor traffo powers up the whole thing perfectly (this is one of my fav all purpose tube box PSUs) with a pair of seperate regulated +HV rails with quite healthy currents!, +/- LV rails good for up to 500mA or so each and a high current dc filtered unregulated heater supply. 

The Orange 86 has it's own regulated HV which also is available to the 'eq+drive' proto as well.

I'm tweaking the PSU to give variable HVs, which can also used for the 6as6 screen and plate supplies. The bipolar supply ( among other things) is set to a voltage divider with pot to give a variable CV from -10V to +10V dc at very low current.

Also have a pot as the 6as6 kathode resistance, with a wired in/out bypass cap.

---

First off, the EQ consumes a lot of the 6as6 gain as makeup, so I don't get any really crazy gains over that pentode (so far). I haven't really achieved very high gains yet, still learning about them.

I've been testing such that I can easily remove the eq feedback around the pentode and see the effect it has.

So, first issue is my eq curves are little weird and second issue is the pentode stage gain is not high enough yet.

I have found so far (as expected!), the screen voltage makes a lot of difference to the pentode setup, as does the cathode bias as well as the input signal voltage and the plate resistor value.

So - all quite standard and yet with issues there.

The triode/pentode mode doesn't do so much yet, but I haven't really found good bias settings yet
so hard to tell while already playing with plate and screen volts etc.

So far, CV -10V to -4V causes no output, CV > -4V thru 0V and to + 4 and beyond volts increases amplitude to a point then no further effect

I seem to end up with around 2.7V on the kathode, +2.5V on the CV, with plate and screens around 120V.

So - quite early on in the fun there - together with playing around with EQ makes for a very interesting and challenging circuit. I may well change it a great deal. I've been subbing the 6as6 with another ef86 just to get a handle on the whole thing!

Not much help as yet on how this pentode works much less sounds! Without even thinking yet of some of the neat twists that Bernbrue is doing   8) 8)

But I'm working on it   

Will post on my progress. 
This guy is my current focus while I do the metal work for some other stuff.

One thing I will say - the orange 86 is very nice and the poorman works very well with it.
If I can get this 'eq + drive' module going, it will be another fine addition to my line up of crazy, modular   channel strips. Funnily enough, I end up using these ones the most.

Cheers

**Links/Attachments:**
- https://groupdiy.com/attachments/vintage_strip6_1-jpg.11878/

### Feb 13, 2012 | **alexc** (2012-02-13T17:42:51+1300)
Here's a link to the Angelfire '3 band eq you can love'   (towards the bottom of the page)

http://www.angelfire.com/electronic/funwithtubes/Amp-Tone-A.html

and a pic of my front panel (so far!)

PS The Angelfire site is pretty awesome. Lots to be learnt there. Thanks Mr Angelfire 8)

**Links/Attachments:**
- http://www.angelfire.com/electronic/funwithtubes/Amp-Tone-A.html
- https://groupdiy.com/attachments/vintage_strip6_2-jpg.11884/

### Feb 13, 2012 | **alexc** (2012-02-13T19:32:31+1300)
Another EQ I like very much could also be adapted - from the fender pa100 mixer amp
(silver face tube). It has +/- Bass and Treble knobs and is surprisingly effective.

In fact that whole input mixer is pretty great sounding. 
I wouldn't at all mind a version of it in rack.

I did a mashup of the relevent circuit section which I've attached.

**Links/Attachments:**
- https://groupdiy.com/attachments/fender_pa100_inputs-jpg.11886/

### Feb 13, 2012 | **drask** (2012-02-13T23:47:20+1300)
Thank's for all Alexc.
It's a very interesting project. I hope to ear sound early 

Great monster =D

### Feb 15, 2012 | **bernbrue** (2012-02-15T06:26:43+1300)
Alexc,
I played around with the ampegs mid range eq section in my prototype right after the 6as6. Holy moly, that´s gonna be implied in the Rude Tube II built. The bright switches and the rest of the EQ section is also very interesting. It might be good to investigate about the 12DW7 , since it is used in the ampeg amp and the "vulture solo" as well. To be continued.
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/attachments/watch-for-midrange-eq-v9pre-jp-gif.11925/

### Feb 15, 2012 | **alexc** (2012-02-15T11:22:06+1300)
very nice - just going thru that ampeg schemo

I completely believe some eq is a great idea with 'the rude tube'.
Rude Tube II  eh?  Awesomely cool.   ;D

And something not too complicated. imho it's actually hard to beat a straight ahead fender/marshall/vox style of eq! Even in a 'studio unit'.

Working on my recalcitrant proto this morning. I've done a fair bit of pentode reading since I last put it down so I hope some good stuff filters thru.

Thanks for the 12DW7 tip - having a look at it now also.

Cheers

### Feb 15, 2012 | **alexc** (2012-02-15T14:20:37+1300)
So back to basics - I have the removed the feedback eq and trying to find operating conditions.

I have so far, with 1vpp input at the grid1 and driving a 100K pot : 

quiescent 6as6 pentode mode :

245Vdc +ve rail, 153Vdc plate voltage thru 100K plate resistor
245Vdc +ve rail, 73Vdc screen voltage thru 390K screen supply resistor
kathode +2.5vdc, CV -2.5Vdc, kathode resistance approx 1.7K on a 2K pot

This is giving output voltage gain of x13 which is very low.

Now varying kathode to 0V gives increasing output voltage with 0.7Vdc giving x40 and 0Vdc giving x80 -> as expected

The CV does nothing from -10Vdc -> -2.5Vdc with zero output voltage
This is where it cuts in giving quite good control of increasing output voltage for -2.5Vdc -> +10Vdc
where voltage gain is max

Not too bad so far - all that is nice and stable and fine. 
Not too much distortion so far, but not yet fine checking.

When the gain of the pentode is high (kathode is closer to 0Vdc), the CV is exerting very smooth control over output gain just like a volume knob.

I noted in triode mode (screen to plate connected) where the operating points were :
  +245V supply, 100K plate, +2.5V kathode  (kathode resistance approx 1.7K on a 2K pot)
      -> gain was x11 (low!) rising to x19 (still low!) 
      -> CV did nothing at all thru the whole -10V -> +10V with a steady voltage gain of 11 or so

I am now trying to find some reasonable values for plate and screen supply, as well as plate and screen resistances etc.

Trying to get the gain high and the CV smooth in pentode mode and see if I can get the CV working in triode mode.

Cheers

### Feb 15, 2012 | **alexc** (2012-02-15T15:13:05+1300)
So increased load on the pentode with thru 500K and now a 1M pot now and thats improved the gains dramatically.

Seeing gain 65x with kathode of +1V and plate voltage 100Vdc, screen voltage 45Vdc
with 1vpp input, 1M pot output

The CV is now better too : 
   -10.0Vdc to -4.3Vdc no effect with a zero output amplitude
   -4.3Vdc to -2.6Vdc is controlling increasing amplitude and the output is crazy distorted
   - 2.6Vdc to +3.5V dc controlling gain nicely and with little distortion 
   +3.5Vdc near maximum level without distortion
   +3.5V+10Vdc in increases amplitude only a little to a maximum with a little distortion

So it is going in the right direction. Still my plate and screen operating points are a little wonky.
I'm trying to get around 120V for both or so.

Looks like my kathode bias will be around 1Vdc so for decent gain.

### Feb 17, 2012 | **alexc** (2012-02-17T21:09:33+1300)
So I have the eq circuit working pretty well now, in addition to the moderate gain (x70) pentode with reasonably stable cv control (-3V to +4V)

I ended up with 3 tubes : 6n2p -> 6as6 -> 6n5p

 input  traffo -> eq network with feedback -> grounded cath   > cath follower
      -> pentode with cv and output divider  -> white cath follower -> output traffo

So now just working on tidying up and then focus on dividing networks, gain staging and zobels
All that and hopefully with reasonable noise performance.

*Then* I can look at some of the funkier  'Bernbrue Rude Tube' stuff.

Great education project.

Cheers

### Feb 17, 2012 | **Kingston** (2012-02-17T21:45:32+1300)
bernbrue said:
			
		
	
	
		
		
			It might be good to investigate about the 12DW7 , since it is used in the ampeg amp and the "vulture solo" as well.
		
		Click to expand...
	

The only thing going on for 12DW7 is that one half is 12AX7 and the other 12AU7. In the ampeg circuit it's used as a cost/space saving trick. In the EQ section only 12AU7 halves are actually used. The 12AX7 halves are used elsewhere as plain gain stages. If you want to replicate that you actually only want a single 12AU7 tube.

Here's more about such filter sections http://www.angelfire.com/electronic/funwithtubes/Amp-Tone-A.html

### Feb 23, 2012 | **alexc** (2012-02-23T23:40:50+1300)
Getting some good performance now with my eq+6as6 proto 

My setup is now :

   600:600 input traffo -> eq network with feedback -> 6n5p grounded cathode+cathode follower 
             -> pregain pot -> 6as6 with CV pot, cathode bias pot, pentode/triode switch
             -> voltage divider + postgain pot
             -> 6n5p white cathode follower -> 15K:600 output traffo

My setup is now stable and reasonably quiet so far with a noise floor allowing quite a bit of gain.
Decoupling B+ for the various stages with dropping resistor + electro cap was important.

Am getting unity gain from the eq -> gca+cf stage and it can swallow around 4Vpp before positive grid.
This is needed because it is driven from an orange86 module. So I have a pretty low gain tube but can handle a lot of signal input. I may change it again, possibly to a 12AY7 or a 6BC8.

I can still easily provide many times that input voltage and overdrive the cheapish/smallish 600:600 (altronics) traffo - has a good bit of 'hair' when pushed.
 
The eq curves I'm still evaluating, but it seems mostly as expected.

Now the 6as6 is giving around 90x gain and the CV control is actually pretty smooth now. The more gain the pentode is providing, the smoother the CV control. It does appear to be doing useful stuff from -3V to +9V or so. I am using 120K plate resistor, 220K+0.22uF screen with 220V B+. Am finding around 57Vdc on the screen and 120V on the plate in  pentode mode.

The cathode bias pot is working really well as is the pentode/triode switch, which more than halves the gain in triode mode.

So now am buttoning up a few things before changing the the screen bias network to something resembling Bernbrue's Rude Tube setup ie. switched cap/resistor combinations. 

Then, I'll start listening to all this and start doing some tuning of the gain staging.

I still have a pair of EL95+Telefunken SE amps to add the monster box   

Anyway, it's getting better all the time  (can't get no worse!)

Cheers

### Feb 24, 2012 | **bernbrue** (2012-02-24T04:52:39+1300)
Hi Alexc,

	
		
			
				alexc said:
			
		
	
	
		
		
			Now the 6as6 is giving around 90x gain and the CV control is actually pretty smooth now. The more gain the pentode is providing, the smoother the CV control. It does appear to be doing useful stuff from -3V to +9V or so. I am using 120K plate resistor, 220K+0.22uF screen with 220V B+. Am finding around 57Vdc on the screen and 120V on the plate in  pentode mode.
		
		Click to expand...
	

I´ve got almost the same loadline and voltages. With these settings the 6AS6 works like a charm. I would love to see a drawing of  your variable power supply (+-15V ?) and how you realized the neg/pos voltage with a pot.

	
	
		
		
			The cathode bias pot is working really well as is the pentode/triode switch, which more than halves the gain in triode mode.
		
		Click to expand...
	

Same thing here. In triode mode from 0 - 0,2 mA there is a quite thin, slightly distorted sound (don´t change that, you´ll love this setting in pentode mode). Turning the bias pot cw from around 0,25 mA to 1mA very clean and rich sound, though almost half the gain in comparision to pentode mode. 

	
	
		
		
			Anyway, it's getting better all the time  (can't get no worse!)
		
		Click to expand...
	

I like this attitude!

I thought a while about the cathode switching. It might be better to put the Lorlin switch between cathode bypass caps and ground. That means that you have to put the inductor before (infront) of the bypass caps. (cathode -> inductor-> all the bypass caps -> Lorlin switch to ground.)

regards
Bernd

### Feb 24, 2012 | **bernbrue** (2012-02-24T05:07:24+1300)
apropo triode pentode switching,
You might try a triode/pentode blending as shown in the schematic attached. The advantage is that the "Squish mode" is already implied in this arrangement. Keep us informed what it does.
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/attachments/blending-between-triodepentode-jpg.12075/

### Feb 24, 2012 | **alexc** (2012-02-24T21:17:48+1300)
Thanks Bernd

Glad to hear that I am converging on some similar operating points. 

My CV voltage is simply a standard pair of LM317/337 regulator circuits set to +/- 10V connected to the outside legs of a 100K lin pot. The pot centre feeds CV input directly.
It is actually a centre tapped pot but it is not neccessary to use this. Works fine as is.

Haven't had any problems with loading the regs (very tiny current) or with added noise.

That pentode/triode morph looks very interesting. I'll definately check that out shortly.
I've been wanting something like this for my current SE amp (parallel pair 6550 8))

I will investigate your suggestion regarding the screen bias arrangement with respect to the ordering of components. Should be doing so in a couple of days. I have to sort out the EQ curves which are giving me a little grief now - have to try a few things there also.

All fun and games on this project - uses up my spare parts and gives me a platform for investigation while I do my more straight-forward projects (is there any such beast?)

Cheers and thanks for the suggestions!

### Feb 27, 2012 | **Niketouille** (2012-02-27T02:06:09+1300)
Hi,
Is that possible to use the rude tube as a mic pre ? I was thinking using the original input stage of the redd and padding the input to use it with line level. Did I miss something ?


---
## PAGE 6

### Feb 27, 2012 | **drask** (2012-02-27T03:20:30+1300)
Hi,
Yes it's possible. We're include a switch for pad on XLR input.

### Mar 22, 2012 | **drask** (2012-03-22T11:03:30+1300)
Audio Demo of Rude Tube : http://www.mediafire.com/?hfjqtqbfitogq7n
regards

### May 5, 2012 | **bernbrue** (2012-05-05T05:30:04+1200)
Rude Tube II ??
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/attachments/rude-tube-ii-jpg.13207/

### May 5, 2012 | **drask** (2012-05-05T08:55:11+1200)
Interesting things Bernbrue.
Mono version so? 

I've almost finish the last prototype 
Untill here all is fine !

### May 7, 2012 | **baadc0de** (2012-05-07T08:27:18+1200)
it would look... well, impressive!

**Links/Attachments:**
- https://groupdiy.com/books/13265/read

### May 7, 2012 | **bernbrue** (2012-05-07T20:30:24+1200)
baadc0de said:
			
		
	
	
		
		
			it would look... well, impressive!
		
		Click to expand...
	

Really nice frontpanel. Unfortunately it won´t work ......................................................  

There is no power switch  ;D ;D ;D ;D ;D
regards
Bernd

### May 7, 2012 | **baadc0de** (2012-05-07T21:40:51+1200)
Just a quirk of mine, I have most of my gear remoted as far as power switches go 

I've refined it a bit, it's very very busy but has all the features  and more. Character means Triode/Pentode. the switch between clean/dirty pots changes between the clean/dirty processing. The FP is made for DIN72 meters, I assume they would meter between 0 and 1 mA?

**Links/Attachments:**
- https://groupdiy.com/books/13274/read

### May 7, 2012 | **bernbrue** (2012-05-07T22:39:50+1200)
Nice! Although the Squish mode is already implied in the Morph potentiometer (blending between Triode/Pentode and Squish) we could provide an extra Squish mode for the first valve stage (EF86 pentode). The meters are 1mA. Have you got a good source for these square meters (actually like the phoenix meters)? I tend to build the prototype completely unbalanced into an old guitar top case (mono only). With all the features a 3HE 19 inch case for a stereo version would be better. Since it´s only a pleasure & leasure project, it´ll take a few months until a working proto is ready to publish.
regards
Bernd

### May 7, 2012 | **bernbrue** (2012-05-07T23:34:21+1200)
Hah, funny! You named it "Audio Destruction Unit". It can destruct audio, but it can also be very subtle.. The other day,  while doing MS mastering, I´ve sent the mid signal through the Rude Tube in Pentode mode with very low Drive setting. The units adds a very pleasant "into the face" character. Amazing!
regards
Bernd

### May 8, 2012 | **baadc0de** (2012-05-08T07:23:26+1200)
I guess I was just too enamored with this:
http://www.youtube.com/watch?v=-D9UwfcivsY&feature=related

I suppose it can be used to gently punchify something, I'll have to build it to find out.. I guess my front panel is still missing one more vital thing.. a DI jack or pair thereof!

### May 8, 2012 | **Kingston** (2012-05-08T08:29:43+1200)
baadc0de said:
			
		
	
	
		
		
			I guess I was just too enamored with this:
http://www.youtube.com/watch?v=-D9UwfcivsY&feature=related
		
		Click to expand...
	

Surely you realise there is some damn impressive mix and bus compressors happening before it was sent to the culture vulture?

That's a great sound, but the only thing I hear from the culture is the usual tube fart people these days are mostly trying to avoid. If that raw mix was sent to tape instead and distorted equally it would actually sound good.

### May 8, 2012 | **baadc0de** (2012-05-08T20:18:47+1200)
Kingston said:
			
		
	
	
		
		
			

	
		
			
				baadc0de said:
			
		
	
	
		
		
			I guess I was just too enamored with this:
http://www.youtube.com/watch?v=-D9UwfcivsY&feature=related
		
		Click to expand...
	

Surely you realise there is some damn impressive mix and bus compressors happening before it was sent to the culture vulture?

That's a great sound, but the only thing I hear from the culture is the usual tube fart people these days are mostly trying to avoid. If that raw mix was sent to tape instead and distorted equally it would actually sound good.
		
		Click to expand...
	
What I read from the youtube description seems to imply that the vulture was first and phoenix for buss compression later. Could be the way you described it too, I haven't had time to play with CV, just heard it once at another studio. Btw, would you care to draw any comparisons of CV against Drive-1?

### May 8, 2012 | **Kingston** (2012-05-08T22:12:31+1200)
baadc0de said:
			
		
	
	
		
		
			What I read from the youtube description seems to imply that the vulture was first and phoenix for buss compression later. Could be the way you described it too, I haven't had time to play with CV, just heard it once at another studio. Btw, would you care to draw any comparisons of CV against Drive-1?
		
		Click to expand...
	

Seems to me there were some crucial steps missing from that youtube description, like how the entire drum mix was carefully crafted. And that compression is unlike any phoenix I've ever heard. What other 2-3 compressors did he not mention? That bass on the other hand is culture vulture exactly as I know it, as are the many demos by drask and bernbrue. I wouldn't put it on a drum bus just like I wouldn't drive drum bus through a guitar preamp either.

As for Drive-1, it's a more subtle thing, and bass is much better controlled (since there's an active EQ stage in it). Something that was designed for bus duties and not so much an obvious "tube effect" unit like the CV. At the most extreme setting it doesn't so much "fart out" like CV, but clips in a strange high gain guitar amp style. That part I don't like so much, but for screaming vocals and hard leads there's probably no equal. Not really my style though, and that's why I'm still (forever?) searching for that golden tube distortion.

I'm actually planning another overkill unit that puts other overkill units to shame. I will steal a trick or two from the CV as well.

### May 8, 2012 | **bernbrue** (2012-05-08T22:31:16+1200)
I´ve never heard or seen a CV in real life, but as far as the Rude Tube is concerned, it compresses in a really nice way. Distortion is different from this typical Marshall/Fender distortion. You may find it nice on synths, bass or even guitar, but it doesn´t sound like a guitar amp.  Clean pentode or triode mode is great for adding 3rd/2nd harmonics, the effect is subtle but clearly audible. I tested the Rude Tube on a drum bus with these settings and I really liked it. Rude Tube II is an attempt to get closer to a guitar amp sound. Cap values play an important role as well. I´ll have to experiment with different values and tubes as well.
regards
Bernd

### May 25, 2012 | **alexc** (2012-05-25T17:34:55+1200)
Well I got back to this and finally am stitching up my version of a eq+preamp with a 6SA6 switchable pentode/triode mode gain stage, variable dc control voltage and variable cathode bias voltage.

So I've settled on cathode bias range of 1V to 5Vdc  and CV range of -7V to +10Vdc and running the pentode mode at a gain of x90 with typical cathode bias of +2.0Vdc and CV of +2.0Vdc. Around 130Vdc on plate and 75Vdc on screen from a 258V B+ regulated.

In triode mode, the gain drops to x21.

It's driving a 100K 'post' pot then into a 6N5P (ac coupled) white cathode follower to 15K:600 output traffo. 

It's fed by a balanced input to small 600:600 input transformer followed by a feedback 3band 
baxandall style EQ using a 6N2P configured as a grounded cathode amp + cathode follower and 100K 'pre' pot.

The gca+cf has a gain of x60 (quite a cold bias) and the eq feedback is around -32db, meaning the whole eq+preamp can easily take input signals from around 4Vpp to 80Vpp. I will adjust the bias of the gca again when I integrate this into it's channel strip. B+ is 285Vdc regulated.

The whole thing is nice and stable and noise is in line with what I expect. I'll focus on that when I integrate this into it's channel strip  (Red47 -> EQ with drive -> Poorman 660).

The frequency response is totally flat 20-20KHz when being driven by my Motu and output to the Motu audio interface.

To Do :

Tweak the pentode/triode biasing of the 6AS6 with a variable mode thingy.

The CV dc voltage could probably use some 'smoothing' if possible to mellow out the transition of the 6AS6 from 'starved plate' kind of sound at negative CV to the 'turbo boost' kind of thing at positive CV. That could include some 'Bernbrue Rude Tube' style filtering around the pentode.

Elevate the heater or add a step-network (more likely) between the gca and cf so as not to exceed the cathode/heater max voltage of the 6N2P tube

-----------   How's it sound?   

GROOT! Very happy right now. 

Playing my guitar thru a clean active DI to around 4vpp into the eq+drive module sounds very nice indeed. Clean to unmistakably crunchy to heavy distortions. Sounds more 'interesting' than my previous 'overdriving of a gca with voltage divider' style of distortion. Much more  crunch more easily achieved without 'fizzyness' using the 'CV' knob and 'pre' knob. Lots of gain adjustment further available on the 'cathode bias' knob. 'Level' knob provides overall gain control. 

The EQ is quite subtle, being a 'hi fi' style baxandall with dBs+15/-15 150Hz, +5/-5 700Hz and +10/-10 1KHz and flat with all bands centred. Makes a nice change from my previous tone stack or pultec styles.

So - very happy indeed. Tubes and transformers with pentode drive. Just fab.

Now to tweak, integrate and cleanup.

Cheers

**Links/Attachments:**
- https://groupdiy.com/attachments/eq-drive_pic1-jpg.13562/

### May 31, 2012 | **bernbrue** (2012-05-31T02:49:36+1200)
Hi Alex,
interesting stuff. I´ve would like to ask a few questions. The CV for G3, is it changing the sound substantially that it is worth to make a bipolar PSU? What would be the ideal fixed voltage to feed G3 for distortion? How are you going to implement this, with a dedicated pot on frontpanel? Would it be possible to combine the adjustable voltage with a dual bias pot? I have a "ready to experiment" setup on my bench right now and start to breadboard the distortion stage shown above. It will be switchable with relays. I´m thinking of combining it with a mono LA2a as a kind of channel strip with mic/line/DI preamp, switchable "flair"or "distortion" tube stage and compressor for guitars, basses and vocals or whatever suits. For smoothing the CV to G3 it might be good to put a cap between G3 and ground.
kind regards
Bernd

### May 31, 2012 | **alexc** (2012-05-31T21:15:57+1200)
Well I'm in the home stretch now!

Got the EQ working as it should, as well as having tamed the  6as6 pentode/triode switching nicely and finally, balanced up the WCF output section. 

Noise floor is pretty good considering all that is going on gain wise here 

Today I did some rearranging of a few things in order to nail down the Orange 86 I am using as the front end.
Noise is really good as stable. Able to switch my mic, line and HiZ inputs and use all of the gain available with an acceptable noise floor. 

On the line input which uses a 600:600 haufe input transformer and no additonal pad  (so far), I am getting noise floors of -82dBu (measured as an spl 20-20KHz) for loopback, -80dbu for maximum nfb and -60dBu at min nfb 

Thats for max 35dB of gain (using 6N1P paralleled to Edcor  15K:600  x5 stepdown traffo on the orange86 output).

So firstly I have to say that the Orange86 is really, really good  8) Well done to Charlie Guavatone!

Now I have theOrange 86 working right, I can say that is is just amazing on an electric guitar - a jazzmaster in this case.  No messing around - turn it up and what a harmonically rich, slightly compressed and authoritative sound it is.
Easily the best clean electricguitar preamp I have built. Awesome harmonic content I've not yet achieved with triodes
(this is my first pentode pre attempt). This into my Motu audio interface input mixer, rounted back out and to a stereo monitor amp - and old hifi with push-pull EL84s   ;D

So - thats *just* the preamp!  I still have to fine tune the ef86 operating point for higher gain than the x64 I seem to be getting right now, but basically its rocking very majorly.

-----

Now the eq with drive section is good - totally flat response at the end of the nfb eq+GCA+CF and into the Rude Tube pentode. 

Very nice curves, quite subtle shelving centre flat. Hifi style. 

The gain across that eq+GCA+CF is more or less unity and can take very hot input signals from the Orange86. Easily up to 38Vpp that it can put out. The nfb part of the eq reduces this way down at the grid of the GCA. I have a 'Pre' pot on the end of the GCA+CF. 

This EQ section picks up some nice GCA+CF warmth along the way too!  That feeds the pentode like in Bernd's Rude Tube. And all is still well and quiet noise wize 

On the 6as6, I have my operating point pretty much sorted, the CV works fine, the pentode mode gain is x90 or so and the triode mode is around 22 or so. I am adding the variable morph to my mode switch : a lorlin switch (Mode) and a pot (Morph).

The CV is done like this : I have a regulated +12/-17V from the Poorman PSU board I'm using in this channel strip.
I feed them to the ends of a 100K pot and take the centre as my CV. I add resistors on each end to match the travel of the pot at the extremes to  around  -7Vdc to +10vdc. I feed that CV into g3 of the pentode.
So this is the 'Drive' knob.

Have a 2K pot on the pentode cathode with a resistor in series to allow me to vary the cathode bias from +6Vdc to +0.5Vdc. So this is the 'Bias' knob.

Now the pentode output is ac coupled to a WCF. I may need to change that because I need some control before the wcf. Can't really put a pot to ground there. Don't want to use global nfb as it would defeat the purpose.

In fact I may not need a 'post' pot, as this is what the bias+drive basically does. Kind of.
Still to finalise that bit. 

I like the step down with the 6n5p wcf with 15K:600 edcor output of the  eq+drive module. Using 220V B+ with 1.5K on the plate, 220R on the kathode and in between tubes. Have 100V in between tubes and +2V or so on the lower kathode. Should be balanced pp for a 15k load. More or less. 

Still have the option to elevate heaters (all the heaters are dc floating and not referenced to ground)

Right - my first problem is I'm seeing some low-freq rollof in triode mode, and additional hifreq roll off in pentode mode of the 6as6. It's independant of level and occurs at the output of the pentode and before the wcf. Taking just the pentode out of circuit and all is flat as.

Still to figure that out too. I thought pentodes didn't have a lot of miller capacitance so it should be something else?

---

And so making great progress. Should be buttoning it up in a week or two. Just need to sort out those things and do the remaining integration and testing.

-----

The rude tube part is really interesting. The CV acts like a 'gain moodulator'. It only does something when the 6as6 is set up for high gain.

In triode mode is does very little (to level - not neccessarily to harmonic structure : still to check that out).
In pentode mode, if the tube is biased for strong gain, the CV is just like a volume control. 
It varies the harmonic structure a lot - obviously, as it is varying the degree of drive going on in the tube.

Still making observations, but in sound it is like a volume control or as a distortion control if you are pushing it already.

So in use, one has the mode to fool with and then the degree of drive. The 6as6 can be fed with anything from 0 to 40Vpp.

Using the 'Pre' knob starts the drive ball rolling and the 'Post' knob is just a master volume.
The crunchiness is dialled in using the bias and drive controls. And maybe the 'morph' too!   ;D

----

Now the CV knob can be somewhat irregular in control depending on where it is. There's a kink around -3Vdc or so.
Before that, the pentode is kind of starved and bedraggled. Very distorty and kind of thin. It goes down all the way to shutting off the tube practically. Above the kink, it's pretty smooth to +2V or so. On to 10V and it increases the gain, but less so as you get closer to +10Vdc. So the action is kind of -3V to +2V but is usable all the way to +10V for the max gain condition.

So the CV probably needs some smoothing. Could be some kind of r-c or evn r-l-c like Bernd!
Not sure yet. Right now it does what I expect from the data sheets more or less. 

What Bernd seems to be doing is linking it to the kathode bias with interesting filtering.
And that's where I'll be soon. Trying some things out and seeing what it's like.

I'm also planning on some simple hpf and lpf at the end of the pentode. 

Have to say, this monster has been a fine learning experience. I went from  never a pentode to listening to the subtlties of pentode screen, suppressor and plate biasing! Not to mention baxandall eq'ing all on top of a Poorman 660. 

This has combined at least four of my favourite things!

Cheers and thanks for reading  that rambling lot.

### May 31, 2012 | **alexc** (2012-05-31T21:37:01+1200)
> The CV for G3, is it changing the sound substantially that it is worth to make a bipolar PSU? What would be the ideal fixed voltage to feed G3 for distortion? How are you going to implement this, with a dedicated pot on frontpanel? 

Probably not. Could get most of the benefit with just 0Vdc to +10Vdc. 
I'm using 'Pre Level' knob -> 'Pentode/Morph/Triode' switch + knob -> 'Drive' -> 'Bias' -> 'Level'  knobs. 

>Would it be possible to combine the adjustable voltage with a dual bias pot? I have a "ready to experiment" setup on my bench right now and start to breadboard the distortion stage shown above. It will be switchable with relays. 

Sure. 

The way I understand it, 'advancing' bias knob increases + bias voltage and so decreases gain.
                                     'advancing' CV on a knob increases CV voltage (from -ve -> =+ve) and increases gain.

But  both the bias and the CV do similar things
ie. allowing more current to flow so really, any linking scheme could have merit. 
Opposing each other or adding to each other or any which way is fine as long as it works.

> I´m thinking of combining it with a mono LA2a as a kind of channel strip with mic/line/DI preamp, switchable "flair"or "distortion" tube stage and compressor for guitars, basses and vocals or whatever suits. 

I would!  My first tube strip is triode pre+fender tone stack+LA2A. It is really good, but I'm thinking I may retweek the input pre. After this experience I think I can do better than the standard 2x AX7 setup.
The hard part is putting in the EQ! 

>For smoothing the CV to G3 it might be good to put a cap between G3 and ground.
That's what I'm hoping. Just to make it a little less twitchy in the -ve  voltage region.

Somehow I think I'll leave the really fancy CV filtering to your design and drask's pcb!
I want to button this puppy up and get it to my lounge room.

Thanks for the rude tube Bernd - tis a lot of fun. (now the crap part of this build is done!)

### Jun 1, 2012 | **alexc** (2012-06-01T18:48:57+1200)
Another good day of diy  

Spent it checking the pm660 module - all working perfectly and fully integrated with a relay bypass.

Worsened noise floor by about 2dB when engaged with no GR and unity gain.
Which is very good.

Adding the rest of the lights and VU long leads worsened again by around 1.5dBu.
Not too bad - I think I can reclaim this when I reference the heaters.
I see up to 3dB or sensitivity to noise with the floating dc heaters.
I have a VU buffer module, so I may use that if it improves distortion and maybe noise.

So far, the Orange86+PM660 and all relays, meters and light shows, gives a noise floor of around -75dBu 
(vs -82dBu for loopback  ('spl' style of measurement, 20Hz to 20Khz) with both at unity,  for line input and outputs connected to my Motu - which is around 7dB worse than loopback.

Tomorrow I do the integration with the eq+drive block and the eq relay bypass.
Hopefully that won't cost too many dBs in noise.

I've reinforced the grounds with heavier guage solid wire to get the dc to ground resistance at all the interconnect ground points as low as I can and it's looking quite good and very stable.

-------------------------

So during my freq sweeps of the orange86, I can see a little low freq roll off - maybe 1dB at 20Hz with a little resonant bump just before. Pretty good.

But I think I have too much hf roll off - about 5dB at 20KHz, starting at around 2.5KHz and 3dB down at 10KHz or so. That's not too good ???   So I need to resolve that too.

It appears to be very similar to what I get with the eq+drive's 6as6 pentode - I think it is screen bias/bypassing which is the culprit in both cases. I know the operating point on each of the pentodes is not quite right.
So I will focus on that shortly.

The PM660 is pretty much completely flat with no GR. It has around 16dB of total gain available with 6N5P signal tubes. Am easily getting 14dB GR here using 5687 side chain tubes.

Under strong GR, all holding together nicely - a tad less hifi than just the orange alone with very nice spongy GR.
I did the usual time constant mods so I have slow to vfast settings.

Apart from my Orange roll off it all works very well. Sounds  bloody great. With moderate GR, say 8dB, and moderately fast release, I don't really hear any additional distortion, so quite happy with that.
More GR at fast settings gets a little more crunch. 

Noise is well below audible even with quite strong levels through out. With around 12dBu of overall gain (making up around 12dB of GR) with no signal, the noise floor is worsened by around a further 5dB to probably -70dBu.

I think I have another 18dB of gain to go before the noise becomes too audible at -60dBu or so. 
Beyond that is noise gate required territory.

This is by far the most challenging part of stringing together a bunch of modules in one box. It takes methodical step by step additive checking until finally the whole stack of plates holds up ;D

All sounding good with electric guitar, with the poorman limiting taking just a little away from the Orange86's full fidelity.

--------------

Tomorrow will be interesting : first time I'll have heard the whole strip together!

Then I can tweak some more rude tube configs before 'finalizing' and printing my front panel label.

Regardz

### Jun 6, 2012 | **bernbrue** (2012-06-06T00:48:42+1200)
Hi Alex,
your progress report is very educative. I´m going to try a few of your ideas soon. I´ve got a new prototype running on my bench now. At the moment I´m testing the 6ak5 (EF95) (G3 interally connected to cathode) as distortion tube, which is very interesting and less harsh in sound in comparison to the 6AS6. I´m trying to find an alternative to the bias setup and different pk modes. I had some hf roll off with the redd preamp as well, which was mainly caused by the missing overall feedback loop and placement of the output pot. I tried it after the ECC88 tube and realized a hf rolloff when decreasing the output volume. I´ll report back soon.
regards
Bernd

### Jun 6, 2012 | **alexc** (2012-06-06T01:44:37+1200)
Sounds very interesting Bernd.

I would like to get to the place where I can audition some of those filtering networks you use. Maybe soon.

I've gone a little pentode mad myself.  ;D   Adding the EF85 to my reading list  ;D

I have my plan for the next tube box - again with the orange 86 then to RuffRecords Helios eq board when it is available,  going to a 6BC5 pentode and onto a single ended 6S4A triode to gapped Carnhill 9600:600.

That will be the front end for my in-progress standalone Poorman MKII, using PM660 PSU as well as inductor PSU.
8x pentode GR tubes. And 10W of PP 6V6 - pure, 'primitive design' brute force cap charging current.

I also am using some of the small power pentodes in SE and  PP amp configs - EF95 and 6AQ5 so far.

---

Just today I slayed the noise dragon in the integration of my Orange86/Baxandall/RudeTube/Poorman strip.
Took a while! Lots of learning regarding grounding schemes, heater schemes and so on.

So far  I have unity gain noise floor losses of 1dB for the Orange, 5dB for the EQ+Rude Tube and 2dB for the Poorman Limiter. I think I can improve the EQ+Rude Tube maybe another 2dB or so.

That just leaves me to figure out the freq response issue on the Orange (high freq rolloff) and the same thing in the 6AS6 pentode mode. Hopefully I can do so soon - I think it is the choice of screen operating points, which I will refine some.

With luck, tomorrow I will implement the mode morph switch/pot and the CV end points (-7V and +10V).

Next day will be the listening where I decide which 6as6 controls to retain from the set of bias, CV, pre, post and morph. Maybe I keep them all!

So happy - I spent days and days 'integrating' the noise out this monster, but the gods have been kind to me.

I'm nearly there. 

What I have heard so far is a BIG step forward from my previous attempts at triode gain stages in terms of complexity and (dare I say it) 'maturity' of the egtr sound. 

I now have a dual AX7 Mesa Blues Rocket distortion box to sell!

And I would never have even tried except for your original Rude Tube work!

Thanks kindly  8)

### Jun 6, 2012 | **bernbrue** (2012-06-06T04:17:51+1200)
Hi Alex,
I just fiddled around with my new prototype. What a pleasure! Concerning G3 of the 6AS6 I tried almost all possible connections and must say that connecting to cathode sounds the best for me. Yes, there is some kind of extra gain and distortion flavour when feeding G3 with 0-10V, but for my taste it´s a little bit to harsh sounding. I tested some cathode bypass caps and I think that I´m going to built it with no cap at all as standard setting and add some switchable bypass caps with inductor in series to ground. I didn´t try a 1M pot for blending between triode and pentode. I simply replaced the pot with a 1M resistor and switched between screen and ground. The triode mode sounds a bit strange (dull). I have to check that. There is also no attenuation in front of the drive pot. Just the drive pot and thats it. A relay simply switches the 6AS6 stage in and out. The REDD Amp is fantastic for DI.  A clean guitar or bass sounds really round and fat. Enjoy the time with listening to your "Frankenstein Channel". 
regards
Bernd

### Jun 6, 2012 | **tardishead** (2012-06-06T18:57:43+1200)
are there still going to be PCBs for this project?

### Jun 6, 2012 | **bernbrue** (2012-06-06T19:00:46+1200)
Hi,
Drask has designed a pcb for this. I don´t know when he is going to let it fab. But yes, there will be a pcb of my 1st prototype.
regards
Bernd

### Jun 8, 2012 | **Zachery** (2012-06-08T16:07:12+1200)
Read through this thread, very interesting actually might be my next build. Quick question I read earlier you didn't use the redd psu, and you used a version of the daoc as the power supply. I notice the daoc operates at approx 235v and your unit runs around 290v. I was just wondering if you could point me in the direction of how to make the psu or update the daoc psu? Not asking for a direct answer or anything, if you want that would help, but Im all about reading and learning so even a point in the right direction would be helpful. 
Thank you.

### Jun 8, 2012 | **bernbrue** (2012-06-08T23:34:54+1200)
Zachery said:
			
		
	
	
		
		
			Read through this thread, very interesting actually might be my next build. Quick question I read earlier you didn't use the redd psu, and you used a version of the daoc as the power supply. I notice the daoc operates at approx 235v and your unit runs around 290v. I was just wondering if you could point me in the direction of how to make the psu or update the daoc psu? Not asking for a direct answer or anything, if you want that would help, but Im all about reading and learning so even a point in the right direction would be helpful. 
Thank you.
		
		Click to expand...
	

Hi,
the high voltage rail is the same as the D-AOC PSU. You´ll see about 290V when measuring before R128 (470R). Look up the schematic and you´ll see what I mean.
regards
Bernd
regard

### Jun 13, 2012 | **alexc** (2012-06-13T23:49:59+1200)
Bit more on my Rude Tube travails ...

After I had integrated my eq+drive module into my Orange86+PM660 channel strip, I found that with the high pentode gain, the noise floor became too high. 

So I began to chase down the cause - I was seeing very high noise increase with the CV and kathode bias set for pentode gain of 33dB, CV at +2V and kathode bias at +2V. Input signal at around 4Vpp.

Firstly I found I had a very high ripple on the rectified, cap filtered heater supply. The standard circuit had 4700uF before a 0.5R dropping resistor and 4700uF after, supplying 4.65A of current. The circuit is referenced to common ground. 

I was seeing around 50mV of hash on heater ground with respect to chassis ground and several volts ! on heater +ve wrt chassis ground. A sawtooth wave shape, 100Hz.

So I added some more capacitance, for a total of 20,000uF at the rectifier +ve and that dropped the noise floor quite a bit. (several dB). 

Some (Duncan PSU) simulations shows that I need more like 50,000uF or 10,000 x current rule of thumb. And placed at the rectifier +ve terminal, before the dropping resistor.

While I wait for more 4700uF caps to arrive, I continued to re-inforce grounds with some small improvement there.

But still no cigar   

I rebuilt my prototype block by block starting with loopback noise floor -> -83dBu (spl 20-20KHz BW)

- WCF ecxtremely quiet - as expected for something with -14dB gain to output  -> -83dBu

- With 30dB gain pentode mode, no variable CV, no pre or post gain pots -> -60dBu
  Not too bad, given I have still quite a bit of heater/PSU hash floating about, maybe 20mV at the grid of the pentode

- added pre and post pentode gain pots with no real difference -> -60dBu
  Pre pot rotation, no effect on noise floor. Post pot improves noise floor as gain is reduced (as expected)

- CV added (+15V connected to -17V thru 100K pot, tap is CV)  -> -48dBu with pentode set for 30dB gain!

So there it is - the CV circuit I have used is adding some huge 50Hz/100Hz spikes.

OK - so I removed the CV and connected 6as6 G3 suppressor to kathode. 
Noise is reduced as before to -60dB. So thats 20dB of noise for a gain of 30dB or so.
I think the additional heater caps should improve that 5dB or so. Maybe 8dB if I am really lucky.

The problem then is :

Kathode bias turns out to be  around 0.5V to get that 30dB gain. 
Biasing colder to 6V or so kills the gain very rapidly.

So if I want lots of gain on the pentode, I need the bias very hot and so it distorts quite ugly-ly!
If I bias cold then tone improves as distortion disappears.

Before, when I could vary the G3 from -4V to +10V and the kathode from 0V to 6V independantly, the distortion was much more contollable and nicer in character.

Connecting the bias and G3 together is basically killing the G3 'gain modulation/multiplication' effect I was seeing.

The guitar now sounds quite 'ring modulation' like with the CV and kathode connected and hot biased (0.5V)  or quite undriven with bias cold (6V). No real useful middle ground. 

---------

I need to check some more but that seems to be happening.

I subded the 6as6 for a standard pentode 6bc5 (G3 to kathode) and found the same sort of effect. Harsh distortion at hot bias or none at cold bias.

Phew! As always, just then you think you have a result, an understanding .... reality pops up and bites your ass :

Cheers

### Jun 19, 2012 | **alexc** (2012-06-19T11:37:31+1200)
I figured out part of my issues - the reason why I have no useful distortion in my eq+drive module is :

When I last wrote that I had achieved some 'grout sound', I had a wiring error in my white cathode follower (wcf) output stage  :

Turns out that the wcf lower tube was turned off due to incorrect wiring, making the top tube function as a sort of grounded cathode amp (GCA) biased very hot (0.5V). It was being fed the huge pentode output, via a 1M 'post' pot and so was distorting this non-WCF GCA stage strongly but controllably.

Which sounded really good  

When I rebuilt that section after calculating the correct biasing, I ended up with a wonderful sounding WCF with no distortion even when fed with very high amplitude signals.

So what I was now hearing was essentially the pentode gain stage alone - because that is being fed by a unity gain eq block (unlike the Rude Tube, with a high gain GCA), it is not easy to distort, occurring only when essentially biasing it at 0V. And the the distortion is is not real nice!

I will now use a parallel GCA , same as Bernd's Rude Tube. For kicks, I will also try a GCA+CF combo as well.

I still haven't resolved my variable CV supply noise issue - I'm using the G3 to kathode connection for now. 
But I hope to sort that out before making a decision about which way is best.

Life's a learning experience!

### Aug 14, 2012 | **glbaudio** (2012-08-14T23:08:52+1200)
for who interested, i've putted a case production request in the DIY-Racked.com site, here the link:
http://www.diy-racked.com/diy-talk/viewtopic.php?f=7&t=212 
pls add any clue to let him do it! ;-)

### Aug 22, 2012 | **bernbrue** (2012-08-22T05:14:18+1200)
glbaudio said:
			
		
	
	
		
		
			for who interested, i've putted a case production request in the DIY-Racked.com site, here the link:
http://www.diy-racked.com/diy-talk/viewtopic.php?f=7&t=212 
pls add any clue to let him do it! ;-)
		
		Click to expand...
	

No,
please don´t do that. I mentioned it in the Rude Tube pcb thread. For personal reason I don´t want to see my project in any of Purushas case. I don´t want that Purusha makes money with my project. I would really appreciate if you respect my opinion. Further details in the pcb thread.
regards
Bernd


---
## PAGE 7

### Aug 22, 2012 | **glbaudio** (2012-08-22T05:23:39+1200)
bernbrue said:
			
		
	
	
		
		
			

	
		
			
				glbaudio said:
			
		
	
	
		
		
			for who interested, i've putted a case production request in the DIY-Racked.com site, here the link:
http://www.diy-racked.com/diy-talk/viewtopic.php?f=7&t=212 
pls add any clue to let him do it! ;-)
		
		Click to expand...
	

No,
please don´t do that. I mentioned it in the Rude Tube pcb thread. For personal reason I don´t want to see my project in any of Purushas case. I don´t want that Purusha makes money with my project. I would really appreciate if you respect my opinion. Further details in the pcb thread.
regards
Bernd
		
		Click to expand...
	
ok, i didn't know this, i will cut this request

### Aug 22, 2012 | **glbaudio** (2012-08-22T05:40:52+1200)
talking about irons...
i have a couple of Sowter 4257 and a couple of Sowter 4498, here the spec of both:
http://www.sowter.co.uk/archive/proaudio.htm

do you think i can use them in this circuit?

### Aug 22, 2012 | **bernbrue** (2012-08-22T06:13:39+1200)
The 4257 could work as input. Not shure. Give it a try. Otherwise take a cheap Edcor or any 1:1 or 2:1 for input/output.
regards
Bernd

### Aug 23, 2012 | **jandoste** (2012-08-23T03:31:05+1200)
Hey Guys,
I got my PCBs and me happy  great job!
I think I need your help   I can't find 100uH[L1] on the mouser website... and also Log 22K  
last question is  where can I find the cheaper E88cc? 
Thanks for any advice...

cheers

### Aug 23, 2012 | **bernbrue** (2012-08-23T04:22:06+1200)
Hi,
Drask is going to open up a "Rude Tube build and help thread". Please ask there for sourcing parts.

http://www.musikding.de/Passive-Bauteile/Transformatoren/Drosseln/Drossel-100uH-0-165A::3128.html

regards
Bernd

### Aug 23, 2012 | **jandoste** (2012-08-23T04:38:28+1200)
Thanks Bernd 

	
		
			
				bernbrue said:
			
		
	
	
		
		
			Hi,
Drask is going to open up a "Rude Tube build and help thread". Please ask there for sourcing parts.

http://www.musikding.de/Passive-Bauteile/Transformatoren/Drosseln/Drossel-100uH-0-165A::3128.html

regards
Bernd
		
		Click to expand...

### Aug 24, 2012 | **glbaudio** (2012-08-24T02:44:01+1200)
my PCB is arrived today...  
i see in the PSU board, on the Relay-Lamp 24V rail, C11 is an electrolitic 25V type (5 mm spacing)...are you sure is enough? with a 24V transformer the voltage in that point should be 33-34V...

### Aug 24, 2012 | **drask** (2012-08-24T03:21:42+1200)
glbaudio said:
			
		
	
	
		
		
			my PCB is arrived today...  
i see in the PSU board, on the Relay-Lamp 24V rail, C11 is an electrolitic 25V type (5 mm spacing)...are you sure is enough? with a 24V transformer the voltage in that point should be 33-34V...
		
		Click to expand...
	
Hi,
Good. 
Oh okay, maybe a error of me when I write the BOM. 
You can put a 35v for to be sure. You can find with the same footprint. 
I can't check before saturday. But I keep you inform 

Jerome

### Aug 24, 2012 | **bernbrue** (2012-08-24T05:47:26+1200)
Jerome,
would you please open a new thread for your Rude Tube pcbs. I would like to keep this thread clean for further developments and mods. So, fellows, don´t post BOM, questions etc. here.
regards
Bernd

### Aug 25, 2012 | **bernbrue** (2012-08-25T01:41:38+1200)
updated the first post
regards
Bernd

### Aug 25, 2012 | **drask** (2012-08-25T08:31:09+1200)
Interesting ... Waiting for audio demo  
Nice work bernd !

### Aug 27, 2012 | **bernbrue** (2012-08-27T20:37:32+1200)
Hi,
I need some help. I would like to implement two preamp outputs in my Rude Tube, one line out (transformer balanced) and another unbalanced output that can be connected directly to a poweramp/guitaramp. My question: can I simply send the unbalanced signal from the ECC88 to a guitaramp? I tried it once and found the output too hot for a guitaramp. Any advise?
regards
Bernd

### Aug 28, 2012 | **RATMNL** (2012-08-28T01:36:40+1200)
If you really want to be sure you could put an impedance-transformer-stage between the tube and the output, acting like a sort of re-amp box?

P.S. I don't know jack, but it sounded logical in my head.

M

### Aug 28, 2012 | **alexc** (2012-08-28T13:49:12+1200)
It is a little tricky in the rude tube arrangement to do an additional hi-Z output of a useful voltage level for a guitar amp.

Taking signal off the line amp tube output will cause loading effects for the balanced output for sure.
But it could be done using an attenuation network. I's just that the main output will be compromised.

You could also try taking off the line driver tube grid with a suitable attenuation network. You'll get some thing working
but again it will certainly compromise the performance of the line amp.

Another possibility is taking off from the cathode of the line amp tube with a suitable network. 
Or even the cathode of the 2nd tube for that matter. 

That would work but the output Z would be on the low side. 
Perhaps you can make a network to increase the Z. 
I think that would be the least bad option.

Bottom line is I don't think it can be done without big compromises.

It really needs an additional tube or transformer  or even (god forbid) a fet or so  

Good luck

### Oct 15, 2012 | **baadc0de** (2012-10-15T23:51:26+1300)
Hey guys,

just checking, but could I use a Carnhill VTB9071 (10k:10k) for input and a VTB2380 (15k:600) for output? Going to finish mine soon..

Cheers,
B.

### Oct 15, 2012 | **RATMNL** (2012-10-15T23:54:00+1300)
wrong thread I think, this is bernd's development thread.. Use the Rude tube Build/help thread

Mark

### Oct 16, 2012 | **alexc** (2012-10-16T01:51:04+1300)
Sure you could. No probs at all with a 10K:10K input feeding the EF86 and a 15K:600 at the output.
The step down at the output works well - I've used that ratio and am very happy with it. 

Some might say that's a great way to go.

Cheers

### Oct 16, 2012 | **baadc0de** (2012-10-16T10:34:29+1300)
alexc said:
			
		
	
	
		
		
			Sure you could. No probs at all with a 10K:10K input feeding the EF86 and a 15K:600 at the output.
The step down at the output works well - I've used that ratio and am very happy with it. 

Some might say that's a great way to go.

Cheers
		
		Click to expand...
	

Thanks, I'll report my findings and maybe some sound samples if people would like to hear what it sounds like with carnhills.

### Oct 17, 2012 | **bernbrue** (2012-10-17T05:34:03+1300)
baadc0de said:
			
		
	
	
		
		
			

	
		
			
				alexc said:
			
		
	
	
		
		
			Sure you could. No probs at all with a 10K:10K input feeding the EF86 and a 15K:600 at the output.
The step down at the output works well - I've used that ratio and am very happy with it. 

Some might say that's a great way to go.

Cheers
		
		Click to expand...
	

Thanks, I'll report my findings and maybe some sound samples if people would like to hear what it sounds like with carnhills.
		
		Click to expand...
	

Hi,
you might need an input pad (12 or 20dB) in front of the input transformer. I found out in my prototype that the EF86 sounds fantastic when a guitar or bass is plugged in via DI. When you insert the Rude Tube in a channel, the line level signal makes the Ef86 distort in a very unpleasent way. The Rude Tube has got plenty of gain to make up the loss. Sound samples are very much appreciated. I´m always curious, with what other people feed this versatile box. 
regards
Bernd

### Oct 17, 2012 | **baadc0de** (2012-10-17T08:37:02+1300)
Sure, I'll put a balanced U pad in front of it. Will do with the samples, as soon as I get my box out of print.

### Dec 10, 2012 | **simonsez** (2012-12-10T01:04:33+1300)
Ok, i made this one, but I have a few question :

1. why you change the anode resistor of the first tube (EF86) to 200k? what if i stay with 100k?
2. I found that LPF freq is not good, too much hi cut, is 0.22uf is right?

	

	
	
		
		

		
			
			{
				"lightbox_close": "Close",
				"lightbox_next": "Next",
				"lightbox_previous": "Previous",
				"lightbox_error": "The requested content cannot be loaded. Please try again later.",
				"lightbox_start_slideshow": "Start slideshow",
				"lightbox_stop_slideshow": "Stop slideshow",
				"lightbox_full_screen": "Full screen",
				"lightbox_thumbnails": "Thumbnails",
				"lightbox_download": "Download",
				"lightbox_share": "Share",
				"lightbox_zoom": "Zoom",
				"lightbox_new_window": "New window",
				"lightbox_toggle_sidebar": "Toggle sidebar"
			}

### Dec 10, 2012 | **bernbrue** (2012-12-10T01:31:03+1300)
Hi,
excellent! Be careful with brandnames and manufactures on frontpanels. It´s a "Rude Tube", nothing else. The reason to change the anode resistor was to increase gain of the EF86. In fact you can stick to the values as used in the REDD47. Choose the HPF cap to your taste. Try different values.
regards
Bernd

### Dec 10, 2012 | **bernbrue** (2012-12-10T02:18:07+1300)
Are the pcbs from Drask? They look self made. Do you like what it does?
regards
Bernd

### Dec 10, 2012 | **RATMNL** (2012-12-10T02:35:30+1300)
Yeah, was wondering the same thing, doesn't look like the pcb...
Also wondering how the Squish ended up on the "function" rotary, If I can see correctly.

### Dec 10, 2012 | **simonsez** (2012-12-10T03:33:33+1300)
Yes, i made my own PCB, squish mode is fixed, no pot. I like squish mode, "less hard" sound, pentode give the most aggresive sound.
The drive pot is very sensitive, i change it to 1M log pot, it's help.
I feel that it was design to be a distortion box, not somthing like tape saturator, to much distortion.

I found that when switch it to pentode mode, the freq respone  change (RMAA test), less bass...but not much, is it normal?

I made it for my self, i hope they don't mind with the front panel.

Btw, anyone run it without output trafo?

### Dec 10, 2012 | **bernbrue** (2012-12-10T03:50:25+1300)
Hi,
you do as you like concerning the frontpanel. Just my opinion. Frequency response changes slightly in pentode mode, that´s  true. Bass response changes a bit. For subtle saturation effect you should try normal, triode mode with drive pot at around 9 o´clock, bias at 0,4 mA. Recover gain loss with output pot. The other day I mixed a drumbus with these settings and I really liked it very much. If you want it to sound a bit harsher use the same settings in pentode mode. Anyway, it´s meant to be a distortion box. I see you didn´t implement the peak modes and put the squish mode on the same rotary switch instead. Good idea. I wouldn´t run the unit without output transformer. When the output cap discharges it could damage your mixer. You even designed your own pcb. You must love it!
regards
Bernd

### Dec 10, 2012 | **simonsez** (2012-12-10T05:11:24+1300)
bernbrue said:
			
		
	
	
		
		
			Hi,
you do as you like concerning the frontpanel. Just my opinion. Frequency response changes slightly in pentode mode, that´s  true. Bass response changes a bit. For subtle saturation effect you should try normal, triode mode with drive pot at around 9 o´clock, bias at 0,4 mA. Recover gain loss with output pot. The other day I mixed a drumbus with these settings and I really liked it very much. If you want it to sound a bit harsher use the same settings in pentode mode. Anyway, it´s meant to be a distortion box. I see you didn´t implement the peak modes and put the squish mode on the same rotary switch instead. Good idea. I wouldn´t run the unit without output transformer. When the output cap discharges it could damage your mixer. You even designed your own pcb. You must love it!
regards
Bernd
		
		Click to expand...
	

Of course i love it,  when put it on the master bus, very subtle setting give the mix a nice character.
Nice project indeed !

Thank you Bernd..

Simon

### Dec 10, 2012 | **simonsez** (2012-12-10T23:10:15+1300)
Any opinion about good 6AS6 tube choices? i'm using Zaerix NOS tube, but i found it's pretty microphonic.

Simon,

### Dec 11, 2012 | **RATMNL** (2012-12-11T00:03:17+1300)
Jerome Adviced Sylvania NOS 6AS6, haven't been able to test them though, bought a few pretty cheap off ebay

### Apr 27, 2013 | **ilfungo** (2013-04-27T04:59:57+1200)
Hi
I can not find a on-on-on switch  for overdrive ...
I can use a rotary switch?
how?
thanks


---
## PAGE 8

### Apr 27, 2013 | **bernbrue** (2013-04-27T05:25:55+1200)
Hi,
yes, of course you can. Take a 3x4 Lorlin, have a look at the schematic and you´ll shurely find out how to connect it.
regards
Bernd

### Apr 27, 2013 | **ilfungo** (2013-04-27T23:27:02+1200)
I'm tryng but i'm confused....
Why 3 pole 4 position switch?
Can you help me with a drawing?
Help please!!!
Thanks

### Apr 28, 2013 | **bernbrue** (2013-04-28T00:08:45+1200)
Hi,
you can use either a 1x12, 2x6 or 3x4 Lorlin switch, but you have to set the stop at position 3. Here is your drawing.
regards
Bernd

**Links/Attachments:**
- https://groupdiy.com/attachments/overdrive-switch-with-lorlin-jpg.20045/

### Apr 28, 2013 | **ilfungo** (2013-04-28T00:17:49+1200)
thanks!!!
I do not know why, but seeing the other switch (on-on-on) seemed much more difficult!
Thanks

### Apr 28, 2013 | **bernbrue** (2013-04-28T00:23:50+1200)
Well, it depends how you want to design your frontpanel. I had to think for more than a few hours how to implement the three position toggle switch. With a Lorlin it´s much easier.
regards
Bernd

### Apr 29, 2013 | **ilfungo** (2013-04-29T04:04:22+1200)
HI bernbrue!!!
Thanks for your help!!!
I've just have some problems:
On DI input ( with guitar) there is no distorsion but only good clean sound
LPF which is the condenser that make the frequency cut? C6?
it's possible to use standard VU meter? What I Must change?
THANKS!!!

### Apr 29, 2013 | **bernbrue** (2013-04-29T04:47:31+1200)
Hi,
yes, C6 is a low pass filter (i.e. high cut). The given value (0,22uF) seems to be a bit too high. Try smaller values (0,1 or 0,068 uF). There should be plenty of distortion with the DI in. Switch to pentode mode, bias at 0mA, crank up the drive pot, switch to overdrive and let the 6AS6 glow. The meters only show the current going through the 6AS6, so Vu meter do not make sense. The 6AS6 won´t work correctly (i.e. distort) without a 1mA meter, bias pot or function switch connected
regards
Bernd

### May 10, 2013 | **ilfungo** (2013-05-10T01:38:31+1200)
hi
I've changed the vu meter with 1ma meter from hairball, but I've some strange problems:
when I change the bias pot the meter go down....
The output pot when go CW increase the distorsion...
for what is 1ma meter ( Level)?
When there isn't signal the meter must stay on the left or full right?
thanks

### May 10, 2013 | **bernbrue** (2013-05-10T02:15:25+1200)
Hi,
the meters show the current going through the 6AS6. They have nothing to do with a VU meter. Turn the bias pot CCW and the meter goes down. Turn the bias pot CW and the meter goes up. Use the trimpot to set the meter to 1mA (full scale). The output of the Rude Tube is very hot. I´m shure it´s your mixer that starts to distort. 
regards
Bernd

### May 10, 2013 | **bernbrue** (2013-05-10T02:29:38+1200)
To get an idea how it behaves and what it does (though it´s different). The bias pot is wired the other way round.

http://www.youtube.com/watch?v=RfosiJZPqWQ

regards
Bernd

### May 10, 2013 | **ilfungo** (2013-05-10T06:35:38+1200)
Thanks
Now everything is clearer
I do not understand one thing ...
In the video, the meter moves based on the input,
my moves imperceptibly ....
Thanks

### May 10, 2013 | **bernbrue** (2013-05-10T06:44:30+1200)
overdrive switch in ? Use pentode mode and crank the drive pot full CW. Set bias to zero mA. As I said, it´s not the same thing.
regards
Bernd

### May 17, 2013 | **ilfungo** (2013-05-17T06:00:43+1200)
Hi 
I've changed LPF cap but the filter is still too strong...
any suggestion?
Thanks

### May 18, 2013 | **ilfungo** (2013-05-18T05:13:26+1200)
???

### Jun 12, 2013 | **ilfungo** (2013-06-12T06:45:54+1200)
My RUDE TUBE is alive!
Wonderful Sound
Beautiful project!
I only made 2 changes:
Input transformer 10k: 600
less input signal more possible shades
output 10k: 10k
I am very happy so I can have even a little saturation to use on Master.
only 2 problems:
I could not get a usable LPF (I changed several capacitors)
LM350 too hot,
after about 2 hours going into protection ...
cooled and everything in place
ideas?
Thanks

### Jun 12, 2013 | **bernbrue** (2013-06-12T08:17:26+1200)
Hi,
mount the lm350 to chassis. Don't forget isolation!! Congratulation!
regards
Bernd

### Jun 12, 2013 | **ilfungo** (2013-06-12T08:21:54+1200)
was already mounted on the chassis
Now try with a very large heat sink
Thanks

### Jun 12, 2013 | **bernbrue** (2013-06-12T08:38:48+1200)
Pictures??

### Jun 13, 2013 | **ilfungo** (2013-06-13T00:59:40+1200)


**Links/Attachments:**
- https://groupdiy.com/attachments/2-jpg.21017/

### Jun 13, 2013 | **bernbrue** (2013-06-13T02:53:23+1200)
Hey, looks great. Some internal shots would be nice as well.
regards
Bernd

### Jun 27, 2013 | **bernbrue** (2013-06-27T03:23:58+1200)
updated first post. New Rude Tube keys  ;D
regards
Bernd

### Jun 30, 2013 | **bernbrue** (2013-06-30T06:57:09+1200)
It works!! 1st post updated.
regards
Bernd

### Aug 16, 2013 | **bernbrue** (2013-08-16T05:53:03+1200)
Hi there,
updated 1st post. A bit of cosmetic work and I´m ready to rock.
regards
Bernd

### Aug 21, 2013 | **bernbrue** (2013-08-21T03:56:09+1200)
made some Sound Demos

### Aug 21, 2013 | **okgb** (2013-08-21T11:15:20+1200)
where's the link ?

### Aug 21, 2013 | **bernbrue** (2013-08-21T21:02:38+1200)
1st post updated with links

### Oct 25, 2013 | **dustbro** (2013-10-25T13:39:38+1300)
Hey Guys!
Is there a self etch pcb file laying around? I wanna play with this over the weekend.
thanks in advance

**Links/Attachments:**
- http://www.allmusic.com/artist/dan-korneff-p604793/credits

### Oct 25, 2013 | **bernbrue** (2013-10-25T23:27:09+1300)
dustbro said:
			
		
	
	
		
		
			Hey Guys!
Is there a self etch pcb file laying around? I wanna play with this over the weekend.
thanks in advance
		
		Click to expand...
	

Hi,
there is no self etch file for this unit. Since there are quite a lot of pcbs out there and only 3-4 units are built, people might having pcbs for sale. Try the black market.
regards
Bernd

### Oct 26, 2013 | **dustbro** (2013-10-26T02:49:13+1300)
Thanks man!

**Links/Attachments:**
- http://www.allmusic.com/artist/dan-korneff-p604793/credits

### Dec 26, 2013 | **mrkrawn** (2013-12-26T08:34:53+1300)
hi guys in few days i'm gonna build the rude tube and i want to know if someone have designed a stero link for this beautifull machine, and also if there are error before i start building.
thank you


---
## PAGE 9

### Dec 26, 2013 | **12afael** (2013-12-26T12:24:51+1300)
mmm stereo link for a distortion??? I think if you find stereo pots and switches would be enough and posibly match parts for better stereo congruence.  I can be wrong, I just check the first page of this project.

### Dec 26, 2013 | **mrkrawn** (2013-12-26T13:21:04+1300)
I think you know thermionic culture vulture mastering.
This one is stereo and very similar to the rude tube.
I really want to use rude tube on a stereo mix or drums bus with reverb and i think is's possible to make a real stereo unit

### Dec 26, 2013 | **korneev** (2013-12-26T20:33:20+1300)
I have finished my version of RT.

**Links/Attachments:**
- https://groupdiy.com/attachments/%D0%A4%D0%BE%D1%82%D0%BE0219-jpg.24502/

### Dec 26, 2013 | **bernbrue** (2013-12-26T22:31:20+1300)
Hi,
there is no dedicated stereo version with a link switch. Just built two channels and try to match parts. Korneeve, very nice unit. Well done!! I would like to see some shots of the innards.
regards
Bernd

### Dec 27, 2013 | **mrkrawn** (2013-12-27T02:08:31+1300)
Ok thanks you bernbrue for your quick answer.
korneev your build looks very good did you find some errors during construction?

### Dec 27, 2013 | **korneev** (2013-12-27T19:36:59+1300)
Picture from the inside ...
To mrkrawn: What do you mean about errors during construction? At the heart of the device is a classic scheme RED47 preamp with the addition of one more stage.

**Links/Attachments:**
- https://groupdiy.com/attachments/f0220-jpg.24508/

### Dec 27, 2013 | **korneev** (2013-12-27T19:47:57+1300)
From another side...

**Links/Attachments:**
- https://groupdiy.com/attachments/f0224-jpg.24510/

### Dec 27, 2013 | **bernbrue** (2013-12-27T21:08:07+1300)
8) Did you make your own pcbs? Excellent job!!!!!!!
regards
Bernd

### Dec 27, 2013 | **korneev** (2013-12-27T22:04:27+1300)
bernbrue said:
			
		
	
	
		
		
			  8) Did you make your own pcbs? Excellent job!!!!!!!
regards
Bernd
		
		Click to expand...
	
Thank you!

### Dec 28, 2013 | **mrkrawn** (2013-12-28T04:36:19+1300)
korneev you do a great job,congratulation, i hope i'll do the same.
For the errors i just want to know if you report some bad values components or orientation on drask pcb but i can see you do your own pcb's.
did you use dual pot's ?

### Dec 28, 2013 | **dmp** (2013-12-28T04:49:01+1300)
Korneev,
Very nice front panel. 
Did you have your front panel made with Front Panel Express?
Would you be willing to share?

### Dec 28, 2013 | **korneev** (2013-12-28T08:05:56+1300)
mrkrawn said:
			
		
	
	
		
		
			korneev you do a great job,congratulation, i hope i'll do the same.
For the errors i just want to know if you report some bad values components or orientation on drask pcb but i can see you do your own pcb's.
did you use dual pot's ?
		
		Click to expand...
	
Good day! All values of the components exactly according to the scheme, which is in this thread. Potentiometers single, discrete level controls on rotary switches.

### Dec 28, 2013 | **korneev** (2013-12-28T08:21:27+1300)
dmp said:
			
		
	
	
		
		
			Korneev,
Very nice front panel. 
Did you have your front panel made with Front Panel Express?
Would you be willing to share?
		
		Click to expand...
	
Yes, the front panel is designed in Front Panel Express. With the sharing, I think it makes no sense, since you'll be much change under the conditions, otherwise you will have to do exactly my version of the schema.

### Dec 28, 2013 | **mrkrawn** (2013-12-28T08:26:05+1300)
Yeah Good news.
With high voltages it's better to have a machine who work fine for first time.
i hate testing high voltatge.
Thanks you korneev.

### Jun 3, 2014 | **dirty1_1garry** (2014-06-03T17:53:07+1200)
New Rude Tube will be ready soon

**Links/Attachments:**
- https://groupdiy.com/attachments/2014-04-14-17-23-18-copy-jpg.27925/

### Jun 3, 2014 | **bernbrue** (2014-06-03T18:53:38+1200)
Cool! I like the golden chickenhead. If you don't want to use amperemeters you should substitute them with a 1k trimpot in order to find a nice bias range for the 6as6.
regards
Bernd

### Jun 3, 2014 | **guavatone** (2014-06-03T19:23:00+1200)
Here's to beautiful boxes!

**Links/Attachments:**
- http://www.guavatone.com/
- https://groupdiy.com/index.php?topic=33657.0

### Jul 24, 2014 | **RogerB** (2014-07-24T19:33:43+1200)
Hi DIYers

The BOM says the meter should be a 1mA meter is this AC or DC? 

Thanks
Rog

### Jul 24, 2014 | **bernbrue** (2014-07-24T20:47:51+1200)
DC
Bernd

### Jul 25, 2014 | **RogerB** (2014-07-25T20:22:04+1200)
Thank you

### Sep 2, 2014 | **bernbrue** (2014-09-02T06:56:14+1200)
I like that British sense of humor  

https://www.youtube.com/watch?v=mYPsAycXeh8

Bernd

### Oct 3, 2014 | **Bobby Baird** (2014-10-03T16:13:20+1300)
Hello,  I will be building a rude tube this winter and I'm wonder if it matters what monacor 1mA meter I get? This site http://www.lautsprechershop.de/index_hifi_en.htm?http://www.lautsprechershop.de/monacor/monacor_selbstbau_einbau_en.htm has 2 different one's with different internal resistance. One is 200 ohm. The other is 60m ohm. Can anyone tell me which one would be suitable? Also any good sowter input output options? Like this http://www.sowter.co.uk/specs/3575.htm. Thanks in advance for any pointers.

### Oct 3, 2014 | **ruffrecords** (2014-10-03T21:41:42+1300)
The Sowter 3575 is an excellent bridging transformer.

Cheers

Ian

**Links/Attachments:**
- http://www.customtubeconsoles.com/
- https://mark3vtm.blogspot.co.uk/
- https://pmtubemixer.blogspot.com/
- http://www.eztubemixer.blogspot.co.uk/
- http://theworldin35mm.com/projectgallery/

### Oct 4, 2014 | **Bobby Baird** (2014-10-04T08:59:23+1300)
This good for output? http://www.sowter.co.uk/specs/9705.htm Thanks Ian.

### Mar 12, 2015 | **XAXAU** (2015-03-12T22:57:33+1300)
Hi Bernbrue!

Will you be making more rude tube pcb's? Or maybe an updated version? I really like that red rude tube mastering version you made, any chance of that happening? Stepped pots and stereo linking perhaps?

Cheers!

### Mar 12, 2015 | **bernbrue** (2015-03-12T23:06:03+1300)
There will be a Rude Tube II version hopefully this year.  And new pcbs of course. 
Bernd

### Mar 13, 2015 | **XAXAU** (2015-03-13T02:09:55+1300)
bernbrue said:
			
		
	
	
		
		
			There will be a Rude Tube II version hopefully this year.  And new pcbs of course. 
Bernd
		
		Click to expand...
	
Sounds great! Personally I prefer expensive parts like ELMA rotarys and such. How do you feel about that?

### Mar 13, 2015 | **bernbrue** (2015-03-13T02:19:10+1300)
We do the design and the pcb. You build it with  whichever  parts  you prefer.  It's your choice, that's diy.
Bernd

### Mar 14, 2015 | **dmp** (2015-03-14T06:44:42+1300)
I'm putting my stereo set of rude tube pcbs on the black market if anyone is interested

### Mar 14, 2015 | **XAXAU** (2015-03-14T13:30:30+1300)
What will the new Rude Tube II be like Bernd? As I said before I'd like it to CV like!  8)


---
## PAGE 10

### Mar 14, 2015 | **bernbrue** (2015-03-14T21:57:48+1300)
yes, it will be CV like.
Bernd

### Mar 15, 2015 | **XAXAU** (2015-03-15T03:45:15+1300)
bernbrue said:
			
		
	
	
		
		
			yes, it will be CV like.
Bernd
		
		Click to expand...
	
Sweet! Now shut up and take my money!

### Mar 15, 2015 | **bernbrue** (2015-03-15T04:47:04+1300)
Sweet! Now shut up and take my money! 
[/quote]

### Mar 16, 2015 | **XAXAU** (2015-03-16T01:10:41+1300)
bernbrue said:
			
		
	
	
		
		
			Sweet! Now shut up and take my money! 
		
		Click to expand...
	

 
[/quote]
It's just a joke man! Less talk means more work gets done! 

Didn't mean anything else by it!

### Mar 16, 2015 | **bernbrue** (2015-03-16T01:23:30+1300)
Add your location to your profile.  Sometimes comments like your last one just lead to misunderstandings, since not everybody speaks English as mother tongue. Setting once location makes it easier especially if you want to sell or buy things in the black market.  So let's move on to important things in life.   8)
Bernd

### Mar 17, 2015 | **XAXAU** (2015-03-17T04:32:23+1300)
bernbrue said:
			
		
	
	
		
		
			Add your location to your profile.  Sometimes comments like your last one just lead to misunderstandings, since not everybody speaks English as mother tongue. Setting once location makes it easier especially if you want to sell or buy things in the black market.  So let's move on to important things in life.   8)
Bernd
		
		Click to expand...
	
Yes sir!  8)

Looking forward to the new Rude Tube mk2!

### Jun 4, 2015 | **KasperNyhus** (2015-06-04T03:01:56+1200)
bernbrue said:
			
		
	
	
		
		
			There will be a Rude Tube II version hopefully this year.  And new pcbs of course. 
Bernd
		
		Click to expand...
	

Hi Bernd
Any update on this? and any chance of you releasing self etching files?
Best Kasper

### Jun 4, 2015 | **bernbrue** (2015-06-04T03:07:04+1200)
No, very busy with Sta Level at the moment. We are working on it, but still a long way to go.
Bernd

### Jul 20, 2015 | **EmptyMusicBox1** (2015-07-20T10:17:43+1200)
hey guys ! how i can start a Rude Tube Project ?

where i can find the PCB and BOm ?
 
do you thik it's possible to make it on 1u ?

thanks for you help

### Jul 24, 2015 | **bernbrue** (2015-07-24T20:57:59+1200)
Hi,
There aren't any pcbs available at the moment. You may have luck in finding someone who sells them in the black market.  Fitting it into a 1 HE enclosure is almost impossible.  The Rude Tube Ivory might be interesting for you. This project is somewhat different from the RT but nice as well. This will fit into a 1U enclosure. You will find pcbs in Zayance White market thread.
Bernd

### Oct 2, 2015 | **Brandmarc** (2015-10-02T09:51:17+1300)
Hi, 
are there any news about the Rude Tube II?
When is it comming?

I want to bulid a Rude Tube Mastering.
Has someone PCBs for Sale for this Project?

Did someone a comparsion between the Rude Tube and the Culture Vulture?

### Dec 12, 2015 | **JingleDjango** (2015-12-12T07:01:23+1300)
Just a note to say that I'm also very interested in the rude tube 2.

### Apr 18, 2016 | **mupersan82** (2016-04-18T07:30:16+1200)
I also want to express my utmost interest in Rude Tube V2, and potentially an update on the progress. Thank you.

### Sep 29, 2016 | **KasperNyhus** (2016-09-29T09:30:51+1300)
mupersan82 said:
			
		
	
	
		
		
			I also want to express my utmost interest in Rude Tube V2, and potentially an update on the progress. Thank you.
		
		Click to expand...
	

+1

### May 6, 2017 | **brndvnrdn** (2017-05-06T23:16:52+1200)
Hi Bernd,

Any updates in regard to the Rude Tube 2 project? It is on the top of my diy list!

### Sep 17, 2017 | **naive1073** (2017-09-17T00:41:09+1200)
Anyone know of a European source for the toroidal?

### Mar 22, 2018 | **ilfungo** (2018-03-22T00:33:33+1300)
Hi
I've some problem on Rude Tube first version.
Have someone a schematic with voltages measured?
thanks!

### Mar 23, 2018 | **ilfungo** (2018-03-23T09:53:38+1300)
ilfungo said:
			
		
	
	
		
		
			Hi
I've some problem on Rude Tube first version.
Have someone a schematic with voltages measured?
thanks!
		
		Click to expand...
	

 ???

### Feb 7, 2020 | **echoplex** (2020-02-07T06:32:05+1300)
It's a old thread, it's a long shot, but any news/update regarding a potential rude tube V2?

### Feb 12, 2020 | **zayance** (2020-02-12T01:01:54+1300)
echoplex said:
			
		
	
	
		
		
			It's a old thread, it's a long shot, but any news/update regarding a potential rude tube V2?
		
		Click to expand...
	

Might be possible to provide an upgraded PCB, depends on time and real demand, will see.

If you have suggestions on design, PM me.

Best,

T.

### Nov 26, 2020 | **flintan** (2020-11-26T00:54:10+1300)
Links and images in the first post seem all dead. Anyone got the schematics and/or audio samples? I'm toying with an idea to build something similar, would be interesting to see/hear.

### Jan 25, 2021 | **flintan** (2021-01-25T06:24:27+1300)
flintan said:
			
		
	
	
		
		
			Links and images in the first post seem all dead. Anyone got the schematics and/or audio samples? I'm toying with an idea to build something similar, would be interesting to see/hear.
		
		Click to expand...
	

 :

### Feb 9, 2021 | **vibrolax** (2021-02-09T10:39:35+1300)
Like you, I've had no luck locating the "official" schematics for the Rude Tube.  I built it anyway on a breadboard with terminal strips.  See reply #82 on page 5 with a pdf attachment of some version of the schematic.  I used the schematic of guavatone's orange86 to see the starting point.  I read through this entire thread.  I found alexc's comments very useful, around page 9.

The PSU is just something I built for breadboarding, with a variable B+ from 30 Vdc - 300 Vdc.

I wired the 6AS6 cathode bias with a 220R fixed resistor into a 5k pot.  No freakin' 1mA meter.  Gives cathode bias between 0.4V and 5V, which yields cathode currents between 1.7 mA and 0.9 mA.

I wired the EF86 with 1M pot for pentode to triode mode morph.

I'm going to explore the operating points of the 6AS6 plate and screen some more, as well the variable dc bias of G3.

I haven't tried triode mode of 6AS6, or the various filtering options.

I'm just using it as a line/instrument level preamp toybox.  It's an interesting platform to explore how to color with small signal pentodes.

Best,
Jon

### Dec 8, 2021 | **fragletrollet** (2021-12-08T07:49:46+1300)
Any news on this thing? I'm betting no but here's hoping

**Links/Attachments:**
- https://groupdiy.com/threads/24ch-api-summing-mixer-dr-2402.56568/post-964043

