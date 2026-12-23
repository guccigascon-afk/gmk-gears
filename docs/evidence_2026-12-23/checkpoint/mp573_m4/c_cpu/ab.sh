for i in 1 2 3 4 5; do for q in 1 0; do for b in a b; do ./sine_$b 1 $q | sed "s/^/$b q$q /"; done; done; done
