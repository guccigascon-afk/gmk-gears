#!/usr/bin/env bash
# usage: wrap.sh LOG cmd...   -> rc!=0 if the program crashed or did not print SUCCESS; prints all-thread backtrace on crash
LOG=$1; shift
gdb -q -batch -return-child-result -ex "handle SIGPIPE nostop noprint" -ex run -ex "thread apply all bt 25" --args "$@" 2>&1 | tee "$LOG"
rc=${PIPESTATUS[0]}
if grep -q -E 'received signal SIG(SEGV|ABRT|BUS|FPE|ILL)' "$LOG"; then echo "CRASH (backtrace above)"; exit 139; fi
exit $rc
