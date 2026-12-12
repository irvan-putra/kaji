# Sudoku uniqueness: the second answer and the unique rectangle

Page: <https://vanipy.com/kaji/sudoku-uniqueness/>

Asked by Irvan in the app on 12 Dec 2026, from a Mini Sudoku No. 487 screenshot: what uniqueness means in a Sudoku and why it matters. He is a software engineer new to Sudoku theory and learns from pictures, so the page is built from grids rather than prose.

Every grid on the page was counted with the completion counter printed on the page, not drawn to look right.

## What the page says

- A second solution is a real thing, not a mistake. The page opens with a mini Sudoku grid holding four empty cells at the corners of a rectangle in rows 1 and 4, columns 1 and 2. It has exactly two completions, and they differ only in those four cells: 1, 5, 5, 1 becomes 5, 1, 1, 5.
- The swap works because the rectangle sits in two regions, so each row, each column and each region still holds both digits once, and nothing outside the rectangle moves.
- Setters want one answer because solving techniques such as the unique rectangle are deductions that assume it, and because an app or a competition marks against one stored grid.
- The unique rectangle, drawn on a real position with 12 empty cells: three corners of the rectangle can only hold 1 or 2, the fourth can hold 1, 2 or 3. A 1 or a 2 there would complete the deadly pattern, so it is 3.
- Where a rectangle can sit in a mini Sudoku: the four cells have to land in exactly two regions, which means either both rows in one two-row band with the columns on either side of the line between columns 3 and 4, or both columns in one three-column stack with the rows across the line after row 2 or row 4. A rectangle spread over four regions is not deadly, because the swap would put two copies of one digit into each of four regions.
- The Mini Sudoku No. 487 board from the screenshot, solved in five forced steps with no guessing: row 2 column 6 is 5, row 2 column 5 is 6 and row 2 column 1 is 2 (the cell he had selected), then column 1 and column 2, then row 1 and column 4, then the last four singles. The finished grid is 651243, 234165, 312654, 465321, 146532, 523416.
- Why the 6 leaves row 2 column 1, the cell he had selected: the maker's route is uniqueness, and a section of its own now draws it before the walkthrough. Row 1 column 2 cannot be 6, since column 2 holds its 6 at row 4, so that cell is down to 2 and 5; row 6 is missing exactly 2 and 5 at columns 1 and 2, so those two cells are down to 2 and 5 as well. Three corners of the rectangle in rows 1 and 6, columns 1 and 2 are therefore limited to 2 and 5, and if row 1 column 1 were also one of those two digits all four corners would hold only 2 and 5 across exactly two regions, one row of two cells in each, which swaps into a second valid grid; a puzzle with one answer cannot be in that state, so row 1 column 1 is 6 and column 1 leaves no 6 for row 2 column 1. The section says in one sentence that the same 6 also leaves that cell by plain forcing on the board as it stands, which is why an earlier explanation took the forcing route, and it keeps the difference between the two arguments: forcing needs only the rules, uniqueness needs the promise of one answer.

## What was checked, and how

- The completion counter on the page (about 40 lines of Python, no library) was run on every grid on the page and the eight rows of the table are its output: 2 completions for the two-answer example, 1 for the unique rectangle position, 1 for the mini Sudoku, 0 for the unique rectangle position with a 1 or a 2 forced into the rectangle corner, and 0, 0 and 1 for the mini Sudoku board with a 2, a 5 or a 6 forced into row 1 column 1.
- The zeros are the mechanism of the technique, not a gap: if a 1 in that corner led to any completion, swapping the four corners would give a second completion of the same puzzle, which the unique solution rules out. The two zeros for row 1 column 1 are the completion counter's view of the corner the uniqueness section argues about, and the 1 for the 6 there is the single answer the board has.
- The four-region shape was checked on a real grid: after the swap, four regions each hold a repeated digit. The single-region shape cannot hold the pattern at all, since a region would need two copies of one digit; 400 generated grids contained none.
- The board was read from the screenshot at higher zoom before it was solved: the pencil marks are 2, 5, 6 at row 1 column 1, row 1 column 2 and row 2 column 1, and 2, 5 at row 6 columns 1 and 2. The video play button covers row 5 column 3; a 6 shows under it and the row forces the 6 anyway, so the cell was treated as empty and filled in step 5.

## Not checked

- The app's own givens are not known. The page treats every digit visible on the board as fixed and the five pencil-marked cells as empty, which is the state he was looking at; it does not claim the original puzzle had one solution.
- No published source for the specific puzzle. Mini Sudoku is a LinkedIn game; the page names it and uses the screenshot only.
- Whether the app marks against a single stored grid is stated as how marking works in general, not verified for this app.

## Sources

- SudokuWiki, Unique Rectangles: the deadly pattern on two rows, two columns and two regions, the four-region shape that is not deadly, the Type 1 case with one guardian candidate, and the condition that the source must guarantee one solution. <https://www.sudokuwiki.org/Unique_Rectangles>
- Wikipedia, Mathematics of Sudoku: a proper puzzle has a unique solution, and the note that solving techniques assume uniqueness. <https://en.wikipedia.org/wiki/Mathematics_of_Sudoku>
- The screenshot Irvan sent of Mini Sudoku No. 487, "Head On", a puzzle by LinkedIn.
