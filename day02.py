example = 'roygbvroygbvroygbv'

# if the program is obbvb
# starts at a red

# so scan the example variable above, and go from r -(1)> o  -(3)> b -(6)> b -(1)> v -(5)? b --> 16 in total

# setup the example as a repeating sequence from example
order_letters = 'roygbv'
# get the chain to work out the distances
chain = list(order_letters)

# let's work through the first example to print the index of r
index_pos_r = chain.index('r')
index_pos_o = chain.index('o')

# program route

# part 1

route = 'obbvb'
route_list = list(route)

running_counter = 0
current_point = 'r'
for new_point in route_list:
    distance_current_to_new_point = chain.index(new_point) - chain.index(current_point)
    if distance_current_to_new_point > 0:
        distance_to_new_point = distance_current_to_new_point
    else:
        distance_to_new_point =  distance_current_to_new_point + 6
    print(f"Going from {current_point} to new point: {new_point}, distance: {distance_to_new_point}")
    current_point = new_point
    distance_current_to_new_point = 0
    running_counter += distance_to_new_point

print(f"Total distance: {running_counter}")

# tests
route = 'roygbv'
route_two = 'vbgyor'
route_three = 'vvvvvv'

input_route  = 'bvobbvbvbrrvvoorrrvbvvbvvgvvogbgvgobrooorbvobbvvrvvrorgorbvovvgorvbbvbrbvovvrorbgvvvbvoboggovogrgvovbvgovrrbgbrborovvbgbobbovvrbgggbvorvvvvbbooovrbbvovvvgvboovbvovvvbrbovrvrbvvgogobvobbbvovovobovgrbrrvbovogvrbggbrvgrbobgvoovvbovbvvvvobbooorbbrovrbgvvrvrorgovgbvvoroorbvrgoggrrgobvvvbogbvvorovvrroooorgovgrvvovbvbvborrvobvbvbgvovrorbrggvbgvvogovovrbrvbovbvvbbbvvggvobvbvgrbbbgvbgbgvgvvbrbgvvrvorvooobboggrvgoovvvobgvvbvrvvbbbobovbobbovbovvovvrogoovvobborrbborbrobbbbggrorrrgvbvooogvvvvovvvvgbobrrvbbbgbbgbgbovbvvvobvovorbooobrbvbbovvbbbovbrvrgvbovrobgbroovrrogrrbgrbobovbvogoogvvvogorvvvgovovbrbvbrvvrrrogbovooogbgvvovvvvbogorgvovvvogoobobvvogbroobvovobobbvvbobrbovgogovrrbrgvrbggbvbbovooobovrvvvbgbvovvoobbgbvgbororvobbrobgovobvbbvvvvvogbvvvorbvrggovvovbbgvrvbrbbbboorooobbbgrvobvbvbrbgvvgbrrvbovoovvrrobrvggbborvbvbvoobgvvvborbvvrvorogbovoroorobrvvoogovobogvoogvbvbvvbbvgogvgrorgovbobbgoobbobbgrvgoorvbgvbrrvovovgvbvrrrgbovoobvvbbgobbrogoorrrbovggvvrvrbbbbrrvbvoovbvrvrrvogvrvbrrvovbobrvbvvrvvrggvbvogovvbrbvbobvvobrbogorgobbovoboorbrvogobrooobo'

route = input_route
# correct answer for Q1: 3865

# Q2:
# start at red

route = 'rybryb'
route_list= list(route)

def calculate_distance_to_point(start_point, end_point) -> int:
    chain = 'roygbv'
    distance = chain.index(end_point) - chain.index(start_point)
    if distance == 0:
        distance += 6
    return distance

assert calculate_distance_to_point(start_point='r', end_point='o') == 1
assert calculate_distance_to_point(start_point='r', end_point='r') == 6
assert calculate_distance_to_point(start_point='r', end_point='y') == 2


from collections import Counter
starting_point = 'r'
chain  = 'roygbv' # chain stays the same
destination_points_counter = Counter(route_list)
# distances_to_point_dct = {}
route_to_take = [starting_point]
print(f'The starting point is as follows: {starting_point}')

while sum(destination_points_counter.values()) > 0:
    for point, frequency in destination_points_counter.items():
        # reset this each time
        distances_to_point_dct = {}
        distance_to_unique_point = calculate_distance_to_point(start_point=starting_point, end_point=point)
        distances_to_point_dct[point] = distance_to_unique_point
        # print(f"Distance to unique point {point}: {distance_to_unique_point}")
        # so here we should choose the max distance, which is the point
        next_point = max(distances_to_point_dct, key=distances_to_point_dct.get)
        route_to_take.append(next_point)
        destination_points_counter[next_point] -= 1
        print(f'next point to take is {next_point}, this is the next starting point {starting_point}')
        starting_point = next_point
        print(f'The route taken so far is: {route_to_take}')
        # print(destination_points_counter)