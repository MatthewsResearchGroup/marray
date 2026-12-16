#!/bin/bash
#
# Run from the CMake build directory, e.g. `cd build && ../bin/run_tests.sh`.

bin/marray_tests
status=$?

if [ -d src/force-cover ]; then

    llvm-profdata merge default.profraw -o default.profdata
    llvm-cov show bin/marray_tests -instr-profile=default.profdata src/marray > coverage.txt
    python3 src/force-cover/fix_coverage.py coverage.txt

fi

exit $status
