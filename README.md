# Week 3 Assignment: Conditions and Loops

## Files

- `grade_reporter.py`: Uses a for loop and conditional statements to assign grades, count passes and failures, and calculate the average score.
- `bug_hunt.py`: Fixes three bugs in a while loop program that calculates the sum of the numbers from 1 to 5.

## Bug Hunt Reflection

The hardest bug to find was the loop condition because it did not produce an error message. The program ran but stopped before including 5, producing 10 instead of the expected 15. I knew something was wrong by comparing the program's output with the required result, then corrected the condition from `count < 5` to `count <= 5`.
