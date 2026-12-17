# Guide Questions

## Task 1

1. **What is the purpose of threading.Thread()?** It creates a new thread object that can run a function in the program.
2. **What happens when start() is executed?** It tells Python to begin running the thread's target function in a separate thread.
3. **What is the purpose of join()?** It makes the calling thread wait until the specified thread finishes.
4. **What happens if join() is removed?** The main program may continue or finish while the worker thread is still running. In the test, `Program completed.` appeared before the numbered thread output.

## Task 2

1. **How many threads are created in the program?** The program creates two worker threads.
2. **Do the two threads execute independently?** Yes, they can run independently and overlap while their sleep calls allow the other thread to execute.
3. **Why might the output order change when the program is executed again?** The operating system and Python scheduler decide which thread runs next, so the line order can change.
4. **What is the difference between sequential and concurrent execution?** Sequential execution runs one operation completely before the next starts. Concurrent execution allows operations to make progress by overlapping.

## Task 3

1. **Why does the main program wait when join() is used?** `join()` blocks the main thread until the download thread finishes.
2. **What happens when join() is removed?** The main program can continue before the download finishes, as shown in the no-join test.
3. **In what situations is thread synchronization necessary?** It is needed when one thread must finish before another continues or when threads share resources and must be coordinated.

## Task 4

1. **What is a shared resource?** A shared resource is a variable or object that multiple threads can read or change.
2. **What is a race condition?** A race condition happens when the final result depends on the timing of operations performed by multiple threads.
3. **What is the purpose of threading.Lock()?** It allows only one thread at a time to enter a protected section of code.
4. **What is a critical section?** A critical section is code that accesses or changes a shared resource and should not overlap with another thread's access.
5. **Why is synchronization important when multiple threads access shared data?** It prevents conflicting updates and helps keep the shared data in a correct, consistent state.

## General Questions

1. **What is the difference between a process and a thread?** A process is an independent program with its own memory, while threads are smaller execution units inside a process that share memory.
2. **What are the advantages of using multithreading?** It can keep a program responsive and allow multiple tasks to make progress at the same time.
3. **How does multithreading improve application responsiveness?** A slow task can run in a worker thread while the main thread continues to respond to the user.
4. **What is the difference between concurrency and parallelism?** Concurrency means tasks are managed as overlapping, while parallelism means tasks execute at the same instant on multiple processors or cores.
5. **Why is a lock necessary when multiple threads access shared data?** A lock prevents threads from changing the same value at the same time and reduces unsafe shared-memory updates.
6. **What might happen if a thread is not properly synchronized?** It can cause incorrect values, lost updates, or unpredictable behavior.
7. **Can multiple threads execute simultaneously on a single-core processor? Explain.** They can make progress concurrently by switching rapidly, but they do not truly execute instructions at the same instant on one core.
8. **How does the operating system manage kernel-level threads?** The operating system schedules kernel-level threads, assigns processor time, and manages their execution and resources.
