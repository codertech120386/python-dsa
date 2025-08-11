# a = ["Dhaval", "Mom", "Dad"]
#
# a_str = ",".join(a)
# print(a_str)
#
# a = """ My name is
# Dhaval"""
#
# a_list = a.splitlines()
# print(a_list)


# rides = ['R1,L1,L2,10', 'R2,L2,L3,30', 'R3,L1,L3,50']


def rides_from_location(rides, location):
    total_duration = 0
    for ride_str in rides:
        ride_name, ride_start, ride_dest, ride_cost = ride_str.split(",")
        if ride_start == location:
            total_duration += int(ride_cost)

    return total_duration


print(rides_from_location(["R1,L1,L2,10", "R2,L2,L3,30", "R3,L1,L3,50"], "L1"))
