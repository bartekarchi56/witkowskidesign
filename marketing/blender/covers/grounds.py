# The one list behind every reel cover: name -> (colour, line 1, line 2). Colours follow each other in this order on the grid:
# blue, mint, lilac. Three reels a row, so each column of the profile keeps its colour as new reels push the old ones along.
BLUE, MINT, LILAC = '#2B47F0', '#8FE0C4', '#C3A6FF'
GROUND = {
    'inside-phone': (BLUE, 'You scan.', 'Then what?'),
    'street':       (MINT, 'They walk', 'right past'),
    'three-oclock': (LILAC, 'Packed at 8.', 'Empty at 3?'),
    'dominoes':     (LILAC, 'One coffee', 'tips the next'),
    'double':       (MINT, 'Quiet hour?', 'Stamp twice'),
    'birthday':     (BLUE, 'Never forgets', 'a birthday'),
    'friend':       (BLUE, 'Bring a friend.', 'Both win'),
    'review':       (MINT, 'Happy guest?', 'Ask for stars'),
    'three-cafes':  (LILAC, 'Three cafés.', 'One card'),
}
