def next_position(position):
    previous_position = [y.copy() for y in position]
    # for i in range(len(previous_position)):
    #     print(previous_position[i])
    for y in range(20):
        for x in range(20):
            neighbour_sum = (previous_position[y-1][x-1]+previous_position[y-1][x]+previous_position[y-1][(x+1)%20]
            +previous_position[y][x-1]+previous_position[y][(x+1)%20]
            +previous_position[(y+1)%20][x-1]+previous_position[(y+1)%20][x]+previous_position[(y+1)%20][(x+1)%20])
            # neighbour_sum = previous_position[y][x]
            # print(neighbour_sum, end = ' ')
            if neighbour_sum == 3:
                position[y][x] = 1
            elif neighbour_sum == 2 and previous_position[y][x] == 1:
                position[y][x] = 1
            else:
                position[y][x] = 0
        # print("")
    # for i in range(len(previous_position)):
    #     print(previous_position[i])
