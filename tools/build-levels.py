# Builds the ASCII rows for levels 1-2..1-5 (python3 tools/build-levels.py out.json). Legend is in index.html.
# Builds World 1 levels 1-2..1-5 as ASCII rows. Rows indexed from the top.
import json, sys

class L:
    def __init__(s, w, h): s.w, s.h = w, h; s.g = [[' '] * w for _ in range(h)]
    def put(s, c, r, ch):
        assert 0 <= c < s.w and 0 <= r < s.h, (c, r, ch)
        assert s.g[r][c] in ' ' or ch in '#~^', ('overlap', c, r, s.g[r][c], ch)
        s.g[r][c] = ch
    def fill(s, c0, c1, r0, r1, ch):
        for r in range(r0, r1 + 1):
            for c in range(c0, c1 + 1): s.g[r][c] = ch
    def ground(s, c0, c1, top): s.fill(c0, c1, top, s.h - 1, '#')
    def block(s, c0, c1, r0, r1): s.fill(c0, c1, r0, r1, '#')
    def water(s, c0, c1, top): s.fill(c0, c1, top, s.h - 1, '~')
    def thornpit(s, c0, c1, row): s.fill(c0, c1, row, row, '^'); s.fill(c0, c1, row + 1, s.h - 1, '#')
    def plank(s, c0, c1, r): s.fill(c0, c1, r, r, '-')
    def vine(s, c, r, n):  # n = length in tiles (V plus n-1 '|')
        s.put(c, r, 'V')
        for k in range(1, n): s.put(c, r + k, '|')
    def items(s, ch, pts):
        for c, r in pts: s.put(c, r, ch)
    def rows(s): return [''.join(r) for r in s.g]

def lvl_1_2():
    l = L(150, 14)
    l.ground(0, 33, 11)
    l.put(2, 10, 'P')
    l.items('o', [(6, 8), (8, 8), (10, 8), (12, 8)])
    l.put(17, 10, 's')
    l.put(19, 3, 'k')                       # first monkey
    l.items('o', [(20, 9), (23, 9), (26, 9)])
    l.block(34, 58, 5, 13)                  # plateau: too high to jump, climb the vine
    l.vine(30, 0, 10)
    l.plank(25, 27, 2); l.put(26, 1, 'S')   # stone: climb to the top of the vine and leap left
    l.items('o', [(30, 11 - 11 + 0) if False else (36, 3), (40, 3), (44, 3), (52, 3), (56, 3)])
    l.plank(40, 42, 2); l.put(41, 1, 'S')   # stone above the plateau
    l.put(48, 4, 's')
    l.ground(59, 80, 11)
    l.put(62, 10, 'C')
    l.put(68, 3, 'k')
    l.items('o', [(65, 8), (67, 8), (71, 8)])
    l.water(81, 91, 12)
    l.vine(85, 1, 8)
    l.items('o', [(83, 7), (87, 7), (89, 7)])
    l.ground(92, 149, 11)
    l.put(98, 10, 'p')
    l.put(106, 3, 'k')
    l.items('o', [(102, 8), (104, 8), (108, 8), (110, 8)])
    l.put(113, 10, 's')
    l.plank(116, 118, 8); l.plank(121, 123, 6); l.plank(126, 128, 4); l.put(127, 2, 'S')
    l.items('o', [(117, 7), (122, 5)])
    l.items('^', [(133, 10), (134, 10)])
    l.items('o', [(138, 8), (140, 8), (142, 8)])
    l.put(146, 10, 'E')
    return dict(id='1-2', name='Monkey Grove', targetTime=85, rows=l.rows())

def lvl_1_3():
    l = L(155, 14)
    l.ground(0, 16, 11)
    l.put(2, 10, 'P')
    l.items('o', [(6, 8), (8, 8), (10, 8), (12, 8)])
    l.thornpit(17, 31, 12)
    l.put(21, 10, 'M'); l.put(27, 10, 'M')
    l.items('o', [(21, 5), (24, 4), (27, 5), (30, 6)])
    l.ground(32, 62, 11)
    l.put(35, 10, 'M')
    l.block(38, 44, 6, 7)
    l.put(40, 5, 'S'); l.put(43, 5, 'l')    # leopard guarding the first stone
    l.items('o', [(46, 9), (48, 9)])
    l.put(52, 10, 's')
    l.plank(55, 60, 5); l.put(59, 4, 'l')   # leopard lurking over the path
    l.items('o', [(55, 9), (57, 9), (59, 9)])
    l.put(64, 10, 'C')
    l.ground(63, 80, 11)
    l.items('o', [(68, 8), (70, 8), (72, 8)])
    l.put(75, 10, 's')
    l.water(81, 95, 12)
    l.vine(84, 1, 7)
    l.put(90, 10, 'M')                      # mushroom over the water
    l.items('o', [(84, 9), (87, 6), (90, 6), (93, 5)])
    l.ground(96, 154, 11)
    l.put(104, 10, 'M')
    l.block(108, 116, 5, 6)
    l.put(112, 4, 'S'); l.put(115, 4, 'l')
    l.items('o', [(109, 4), (110, 4)])
    l.put(122, 10, 'p')
    l.put(128, 10, 's')
    l.items('^', [(133, 10), (134, 10), (135, 10)])
    l.items('o', [(124, 8), (126, 8), (134, 7)])
    l.put(140, 10, 'M')
    l.plank(142, 145, 5); l.put(144, 4, 'S')
    l.items('o', [(146, 9), (148, 9)])
    l.put(151, 10, 'E')
    return dict(id='1-3', name='Mushroom Hollow', targetTime=85, rows=l.rows())

def lvl_1_4():
    l = L(165, 14)
    l.ground(0, 40, 11)
    l.put(2, 10, 'P')
    l.put(10, 10, 's')
    l.items('o', [(6, 8), (8, 8), (14, 8), (16, 8)])
    l.put(28, 10, 'j')
    l.plank(25, 30, 8); l.items('o', [(26, 7), (28, 7), (30, 7)])
    l.thornpit(41, 58, 12)
    l.vine(44, 1, 6); l.vine(49, 1, 6); l.vine(54, 1, 6)
    l.put(51, 3, 'S')                       # between the vines, high up
    l.items('o', [(46, 7), (51, 7), (56, 7)])
    l.ground(59, 85, 11)
    l.put(61, 10, 'C')
    l.put(72, 10, 'j')
    l.put(78, 3, 'k')
    l.items('o', [(65, 8), (67, 8), (76, 8), (80, 8)])
    l.thornpit(86, 115, 12)
    l.vine(89, 1, 6); l.vine(94, 2, 5); l.vine(99, 1, 7); l.vine(104, 2, 5); l.vine(109, 1, 6)
    l.items('o', [(91, 7), (96, 7), (101, 7), (106, 7), (111, 7)])
    l.ground(116, 164, 11)
    l.put(118, 10, 'C')
    l.put(122, 10, 'p')
    l.plank(124, 126, 8); l.plank(128, 130, 6); l.put(129, 4, 'S')
    l.put(136, 10, 'j')
    l.items('^', [(142, 10), (143, 10)])
    l.put(150, 10, 'M')
    l.plank(147, 149, 4); l.put(148, 3, 'S')
    l.items('o', [(132, 8), (138, 8), (155, 8), (157, 8)])
    l.put(161, 10, 'E')
    return dict(id='1-4', name='Jaguar Ridge', targetTime=95, rows=l.rows())

def lvl_1_5():
    l = L(150, 22)
    l.ground(0, 30, 19)
    l.put(2, 18, 'P')
    l.put(12, 18, 's')
    l.put(20, 11, 'k')
    l.items('o', [(6, 16), (8, 16), (17, 17), (19, 17), (23, 17)])
    l.water(31, 35, 20)
    l.ground(36, 60, 19)
    l.block(44, 50, 14, 15)
    l.put(45, 13, 'S'); l.put(49, 13, 'l')
    l.put(41, 18, 'M')
    l.put(57, 18, 'j')
    l.items('o', [(38, 16), (52, 17), (54, 17)])
    l.water(61, 72, 20)
    l.vine(64, 9, 6); l.vine(69, 9, 6)
    l.items('o', [(63, 15), (66, 15), (69, 15), (71, 15)])
    l.ground(73, 149, 19)
    l.put(75, 18, 'C')
    l.put(78, 18, 'p')
    l.plank(80, 83, 16)
    l.block(86, 90, 13, 13)
    l.vine(94, 3, 9)
    l.plank(89, 91, 3); l.put(90, 2, 'S')   # leap left from the top of the tall vine
    l.block(98, 106, 7, 8)
    l.put(104, 6, 's')
    l.put(101, 2, 'k')
    l.plank(109, 111, 4)
    l.block(114, 140, 3, 4)
    l.put(120, 2, 'p')
    l.put(128, 2, 'j')
    l.put(117, 2, 'C')
    l.items('o', [(81, 15), (88, 12), (99, 5), (102, 5), (110, 3), (116, 1), (124, 1), (132, 1)])
    l.items('^', [(143, 18), (144, 18), (145, 18)])
    l.put(147, 17, 'S')
    l.put(137, 2, 'E')
    return dict(id='1-5', name='Sunfall Summit', targetTime=120, rows=l.rows())

LEVELS = [lvl_1_2(), lvl_1_3(), lvl_1_4(), lvl_1_5()]
if __name__ == '__main__':
    json.dump(LEVELS, open(sys.argv[1] if len(sys.argv) > 1 else 'levels.json', 'w'))
    for L_ in LEVELS:
        print(L_['id'], L_['name'], len(L_['rows'][0]), 'x', len(L_['rows']))
