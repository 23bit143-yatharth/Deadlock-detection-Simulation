🧮 Deadlock Detection and Recovery Simulation 
📘 Overview

This project simulates deadlock detection and recovery in an operating system using the Banker’s Algorithm.
It helps demonstrate how a system can determine whether it is in a safe or unsafe (deadlocked) state, and how to recover by preempting processes.

🚀 Features

Detects if the system is in a safe or deadlocked state.

Implements the Banker’s Algorithm for safe sequence detection.

Simulates deadlock recovery by preempting one process at a time.

Interactive input for easy testing.

🧠 Concepts Used

Processes and Resources

Allocation Matrix

Maximum Need Matrix

Available Resources

Need Calculation: Need[i][j] = Max[i][j] - Alloc[i][j]

Safe Sequence Detection

Deadlock Recovery Simulation

🧩 Input Format

You will be prompted to enter:

Number of processes

Number of resource types

Allocation matrix

Maximum matrix
