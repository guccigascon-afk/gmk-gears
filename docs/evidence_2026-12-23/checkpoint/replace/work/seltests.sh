#!/bin/bash
# seltests.sh: kit tests that touch fitting or the gates, on four copies; one after another
W=/tmp/claude-0/s/965460109556/scratchpad/replace
for t in test_coverage_matrix test_dsp_stamp test_m2_curve_pentode test_release_attacks test_slim_portable test_n5_gate_hardening test_gate_integrity test_audit_indeterminate test_ospick_rules test_anchor_signal_path; do
 for c in orig control patchedm; do cd $W/kt/$c/kit; s=$(date +%s); timeout 900 python3 -I tests/$t.py $W/kt/$c/kit/tools/gmk.py > $W/logs/sel_${c}_$t.txt 2>&1; echo "$t $c rc=$? $(( $(date +%s)-s ))s $(grep -cE 'FAIL' $W/logs/sel_${c}_$t.txt) FAIL-lines | $(tail -1 $W/logs/sel_${c}_$t.txt | cut -c1-90)"; done; done
