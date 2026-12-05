def count_squares(board):
    h,w = len(board), len(board[0])
    total = 0
    rows = list(map(lambda x: int(x,2), board))
    for span in range(1, h):
        for b in range(span):
            a=span-b
            for y in range(h-span):
                corners = (rows[y]>>b) & (rows[y+b]>>span) & (rows[y+span]>>a) & rows[y+a]
                total += corners.bit_count()
    return total

lines=open("input1.txt").read().splitlines()
board = list(map(lambda x: x.replace("#","1").replace(".","0"),lines))
print(count_squares(board))
