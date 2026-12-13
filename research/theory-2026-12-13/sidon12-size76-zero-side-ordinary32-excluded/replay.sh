#!/bin/sh
set -eu
# Run from the directory containing lift.cpp, with GCC and assertions.
g++ -O3 -march=native -std=c++17 lift.cpp -o lift
for d in 3 5; do
    for e in 0 1; do
        if test "$e" = 0; then scopes=all; else scopes="0 1 2 3 4 5 6 7"; fi
        for scope in mini $scopes; do
            set +e
            ./lift "$d" "$e" "$scope"
            x=$?
            set -e
            echo "exit $x"
            test "$x" = 0
        done
    done
done
