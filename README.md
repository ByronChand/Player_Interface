# Player Interface

## Overview

This project implements a simple **player movement system** using object-oriented programming principles in Python. The system includes an **abstract `Player` class** and a **concrete `Pawn` subclass**. The classes allow a "player" to move randomly on a 2D grid, track its movement path, and "level up" to gain additional movement options.

This implementation fulfills the requirements of the assignment by correctly defining an abstract interface, concrete subclass, and movement logic.

---

## Classes

### `Player` (Abstract Base Class)

The `Player` class defines the interface and common behavior for all player types.

#### Attributes:

* `moves`: A list of allowed moves (initialized as empty in the base class).
* `position`: The current `(x, y)` coordinates of the player (initialized to `(0, 0)`).
* `path`: A list that tracks the sequence of positions visited (initialized with the starting position).

#### Methods:

1. **`make_move()`**

   * Selects a random move from the `moves` list using `random.choice()`.
   * Adds the move's `(dx, dy)` values to the current position.
   * Updates the `position` attribute and appends the new position to `path`.
   * Returns the new position.

2. **`level_up()`** (abstract method)

   * Declared as `@abstractmethod`.
   * Forces all subclasses to implement a `level_up` method, which modifies available moves.

This structure ensures that any subclass of `Player` will implement `level_up()` while inheriting common movement behavior.

---

### `Pawn` (Concrete Subclass)

The `Pawn` class represents a simple player type that can move one unit in the four cardinal directions and later "level up" to move diagonally.

#### Initialization:

* Uses `super().__init__()` to call the parent constructor, initializing `position`, `path`, and `moves`.
* Sets the initial `moves` list to:

  ```python
  [
      (0, 1),   # up
      (0, -1),  # down
      (-1, 0),  # left
      (1, 0)    # right
  ]
  ```

#### `level_up()` Method:

* Adds diagonal moves to the existing `moves` list:

  ```python
  [
      (1, 1),
      (1, -1),
      (-1, 1),
      (-1, -1)
  ]
  ```
* After leveling up, the Pawn can move in **all eight directions**.

---

## Example Usage

```python
pawn = Pawn()
print(pawn.position)      # (0, 0)
pawn.make_move()          # Random move from [(0,1), (0,-1), (-1,0), (1,0)]
print(pawn.position)      

pawn.level_up()           
print(pawn.moves)         # Now includes diagonals
pawn.make_move()          # Random move including diagonals
print(pawn.position)
```

---

## How This Code Meets Assignment Requirements

1. **Abstract Player class**:

   * Inherits from `abc.ABC`.
   * Defines `make_move` and abstract `level_up` methods.

2. **Player attributes**:

   * `moves` initialized to `[]`.
   * `position` initialized to `(0, 0)`.
   * `path` initialized with the starting position.

3. **make_move functionality**:

   * Randomly selects a move from `moves`.
   * Updates `position` and `path`.
   * Returns the new position.

4. **Pawn class**:

   * Inherits from `Player` and calls `super().__init__()`.
   * Initializes `moves` for up, down, left, and right.
   * Implements `level_up` to add diagonal moves.

5. **Testable behavior**:

   * `Pawn` is instantiable.
   * Moves are correctly updated and tracked.
   * `level_up` extends movement options as required.

---

## Summary

This project demonstrates how **abstract base classes** can define a contract for subclasses while **allowing concrete implementations** to provide specific behavior. The `Pawn` class fulfills the assignment’s requirements by initializing moves, enabling random movement, and expanding capabilities with `level_up`.