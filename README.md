# alche-interview

Interview preparation problems, written in Python 3 (Ubuntu 14.04 LTS, python3 3.4.3).

## Requirements

- Editors allowed: `vi`, `vim`, `emacs`
- First line of every file: `#!/usr/bin/python3`
- Files end with a new line and are executable
- Code follows PEP 8 (1.7.x)
- No module imports allowed
- All modules and functions are documented

## Projects

### rain

`rain/0-rain.py` - `def rain(walls)`

Given a list of non-negative integers (wall heights, each with width 1),
returns how many square units of water are retained after it rains.
The ends of the list are not walls, so they hold no water. An empty list
returns `0`.

```
$ ./0-main.py
6
6
```
