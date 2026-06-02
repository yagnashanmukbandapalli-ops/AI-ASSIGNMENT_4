# AI Assignment 4 – Constraint Satisfaction Problems

This assignment explains how different problems can be solved using Constraint Satisfaction Problem (CSP) methods and backtracking.

## 1. Australia Map Coloring

In this problem, colors such as Red, Green, and Blue are assigned to Australian regions like WA, NT, Q, SA, NSW, V, and T. The main rule is that neighboring regions should not have the same color. Here, regions are variables, colors are domains, and neighboring conditions are constraints.

## 2. Telangana Map Coloring

This problem applies the same CSP idea to the 33 districts of Telangana. Each district is given one color from Red, Green, Blue, and Yellow. The backtracking method checks that adjacent districts do not get the same color.

## 3. Sudoku Solver

The Sudoku solver treats every empty cell in the 9×9 grid as a variable. The possible values are numbers from 1 to 9. The constraints make sure that numbers are not repeated in any row, column, or 3×3 box. Backtracking is used to complete the puzzle correctly.

## 4. Crypt-Arithmetic Problem

This part solves the SEND + MORE = MONEY puzzle. Each letter is assigned a different digit from 0 to 9. It also ensures that starting letters do not take zero. Backtracking is used until the equation becomes valid.

## Main Features

* Uses CSP concepts
* Applies backtracking search
* Checks constraints for every assignment
* Suitable for different AI-based problems
* Easy to understand and implement

## Limitations

* Uses only simple backtracking
* Does not include advanced methods like MRV or AC-3
* May take more time for larger problems

## Applications

* Map coloring
* Sudoku and logic puzzles
* Scheduling problems
* Resource allocation
* Artificial Intelligence problem solving

## Conclusion

This assignment shows that CSP with backtracking is a useful method for solving logical and real-world problems by satisfying all given constraints.
