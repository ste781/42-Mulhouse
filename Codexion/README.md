*This project has been created as part of the 42 curriculum by snannett.*

# Codexion

## Description

Codexion is a C concurrency simulation in which coders share a circular table and compete for USB dongles connected to a central quantum compiler. Every coder runs in its own POSIX thread. To compile, a coder needs the dongle on each side; after compiling, the coder releases both dongles, debugs, refactors, and then tries to compile again.

The goal is to coordinate access to the shared dongles without deadlocks or starvation, enforce a cooldown after each dongle is released, and detect a coder's burnout deadline accurately. The simulation ends either when any coder burns out or when every coder has completed the required number of compiles.

The program supports two dongle-arbitration policies:

- **FIFO (First In, First Out):** requests are served in arrival order.
- **EDF (Earliest Deadline First):** the request with the earliest burnout deadline is served first. A coder's deadline is `last_compile_start + time_to_burnout`.

## Instructions

### Build

Build the `codexion` executable from the repository root:

```sh
make
```

The project is expected to compile as C with `-Wall -Wextra -Werror -pthread`. Common Makefile targets are:

```sh
make        # build codexion
make clean  # remove object files
make fclean # remove object files and the executable
make re     # clean and rebuild
```

### Run

All eight arguments are mandatory and must be supplied in this order:

```text
./codexion number_of_coders time_to_burnout time_to_compile time_to_debug time_to_refactor number_of_compiles_required dongle_cooldown scheduler
```

All time values are in milliseconds. The numeric arguments must be integers; negative values and malformed/non-integer values are invalid. `number_of_coders` represents both the number of coder threads and, for a multi-coder table, the number of dongles. The scheduler must be exactly `fifo` or `edf` (lowercase).

Example using FIFO:

```sh
./codexion 5 800 200 200 200 3 10 fifo
```

Example using EDF:

```sh
./codexion 5 800 200 200 200 3 10 edf
```

The examples illustrate argument order and valid scheduler names; actual timing and the final result depend on scheduling and system load.

### Argument reference

| Argument | Meaning |
| --- | --- |
| `number_of_coders` | Number of coders; each coder is numbered from 1 through this value. |
| `time_to_burnout` | Maximum time, in milliseconds, by which a coder must start its next compile. The initial interval starts at simulation start; later intervals start at the coder's previous compile start. |
| `time_to_compile` | Time spent compiling while holding two dongles. |
| `time_to_debug` | Time spent debugging after compilation. |
| `time_to_refactor` | Time spent refactoring after debugging. When refactoring ends, the coder immediately attempts to acquire dongles again. |
| `number_of_compiles_required` | Stop successfully once every coder has compiled at least this many times; otherwise stop on burnout. |
| `dongle_cooldown` | Time after release during which that dongle cannot be acquired again. Each released dongle observes its cooldown. |
| `scheduler` | `fifo` for request-arrival order, or `edf` for the earliest burnout deadline. |

With one coder, the subject specifies one dongle on the table. Because compiling requires two dongles, that case cannot complete a compile and will end through burnout unless the program defines a different outcome; refer to the implementation's behavior when testing this edge case.

### Output

State-change messages use this format:

```text
<timestamp_in_ms> <coder_number> <message>
```

The defined messages are:

```text
<time> <coder> has taken a dongle
<time> <coder> is compiling
<time> <coder> is debugging
<time> <coder> is refactoring
<time> <coder> burned out
```

A coder must acquire two dongles to compile, so the log shows two `has taken a dongle` messages before that coder's `is compiling` message. Output lines must not interleave. The burnout message must be printed within 10 ms of the actual deadline being missed, subject to the stated minimal hardware/OS timing tolerance.

Example log shape (timestamps are illustrative):

```text
0 1 has taken a dongle
1 1 has taken a dongle
1 1 is compiling
201 1 is debugging
401 1 is refactoring
402 2 has taken a dongle
403 2 has taken a dongle
403 2 is compiling
603 2 is debugging
803 2 is refactoring
1204 3 burned out
```

## Thread synchronization mechanisms

The subject requires one POSIX thread per coder and a separate monitor thread for burnout detection and shutdown. The code files were not present among the supplied uploads, so the exact mutex/condition-variable/event layout and lock ownership in the `snannett` implementation could not be inspected. The points below describe the required synchronization contract; confirm the concrete names and control flow against the source before treating them as a line-by-line implementation description.

The subject requires `pthread_mutex_t` protection for each dongle and serialized logging. A mutex-protected dongle state prevents two coders from claiming the same dongle concurrently; an output mutex should ensure that a complete log line is written without interleaving. Shared simulation/monitor state”such as the stop condition, compile counts, and each coder's most recent compile-start time”also needs an appropriate synchronization protocol so the monitor cannot act on stale or partially updated data.

`pthread_cond_t` condition variables may coordinate waiters. A waiting coder can be awakened when a dongle becomes available, its cooldown expires, or the simulation stops; wait predicates must be rechecked under the associated mutex after every wake-up. Timed waits can support deadline-aware waiting and responsive shutdown. Created threads must be joined, and initialized synchronization objects must be destroyed during cleanup.

The mandatory specification requires a custom priority queue (heap) for arbitration rather than a standard-library priority queue. Its ordering is FIFO arrival order under `fifo`, and earliest burnout deadline under `edf`; equal EDF deadlines require a deterministic tie-breaker. The heap's shared state must be protected while requests are inserted, selected, or removed. Chapter VII asks the README to explain a custom event implementation as well. Since no source was supplied for inspection, this README cannot identify whether or how the implementation uses such an event; if present, document its state, mutex protection, and condition-variable signaling here. Coders must not communicate directly with one another; shared state and notifications provide the coordination path.

These are the race conditions the synchronization design must prevent: competing dongle claims, missed or stale availability notifications, interleaved output, and unsynchronized monitor/coder updates. Validate the exact locking, signaling, and event sequence in the implementation source.

## Blocking cases handled

- **Deadlock and Coffman conditions:** Coders compete for two resources, so taking one dongle and waiting indefinitely for the second can create circular wait and hold-and-wait. The solution must prevent that stateâ€”for example, by granting a pair atomically or using an equivalent deadlock-prevention protocol that breaks a Coffman condition. The required implementation detail cannot be confirmed because the code was not supplied.
- **Starvation and fairness:** The subject requires a custom heap to select requests by the configured policy rather than letting arbitrary mutex wake-up order decide access. FIFO preserves request arrival order. EDF prioritizes the earliest deadline (`last_compile_start + time_to_burnout`) and requires a deterministic tie-breaker. Liveness under EDF must be guaranteed when parameters are feasible; the implementation's actual guarantees and edge conditions cannot be confirmed without its source.
- **Cooldown:** A released dongle is unavailable until its own cooldown interval has elapsed. A waiter must not treat release alone as availability; it must also respect the dongle's cooldown deadline.
- **Burnout detection:** Burnout is based on failing to *start* the next compile within `time_to_burnout` milliseconds from simulation start or the previous compile's start”not from compile completion. The separate monitor must detect the deadline precisely, stop the simulation, and print the burnout message within 10 ms of the actual burnout time.
- **Concurrent stopping and completion:** Burnout and the all-coders-completed condition can occur near each other. The shared stop/completion state must be synchronized so that threads observe a consistent terminal result and exit cleanly.
- **Log serialization:** All state messages are guarded by output synchronization so messages from concurrent coder threads and the monitor cannot interleave on a line.
- **Single-coder edge case:** The specified one-coder setup has one dongle, while a compile requires two. The acquisition logic must not wait forever without allowing the monitor to terminate the simulation on burnout.

## Usage examples

Run a short FIFO simulation:

```sh
./codexion 4 1000 100 100 100 2 5 fifo
```

Run the same parameters with earliest-deadline-first arbitration:

```sh
./codexion 4 1000 100 100 100 2 5 edf
```

A typical coder lifecycle is:

```text
has taken a dongle
has taken a dongle
is compiling
is debugging
is refactoring
```

That cycle repeats until all coders reach `number_of_compiles_required`, or until a coder misses its next compile-start deadline and burns out.

## Resources

- 42 Codexion subject, especially Chapters Vâ€“VII (rules, mandatory requirements, and README requirements).
- The Open Group Base Specifications, POSIX Threads (`pthread_create`, mutexes, condition variables, and thread lifecycle): <https://pubs.opengroup.org/onlinepubs/9699919799/idx/threads.html>
- Linux man-pages, `pthreads(7)`: <https://man7.org/linux/man-pages/man7/pthreads.7.html>
- Linux man-pages, `pthread_cond_wait(3)`: <https://man7.org/linux/man-pages/man3/pthread_cond_wait.3.html>
- Linux man-pages, `gettimeofday(2)`: <https://man7.org/linux/man-pages/man2/gettimeofday.2.html>
- E. W. Dijkstra, â€œHierarchical ordering of sequential processesâ€ (the dining philosophers problem and resource-ordering concepts).

### AI usage

AI assistance was used to extract and organize the requirements in the Codexion subject and to draft this README, including the argument reference, usage examples, and explanations of the required concurrency concepts. No AI-generated project source code is represented as verified in this document. Any AI-assisted technical explanation should be checked against the implementation and discussed with peers; the author remains responsible for understanding and validating the project.
