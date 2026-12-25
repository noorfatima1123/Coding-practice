def main():
    distance=float(input("What is the total distance(km) of the trip? "))
    fuel_average=float(input("What is the average of the fuel(km per litre) of the car? "))
    capacity=float(input("What is the Fuel tank capacity(litres) "))
    price=float(input("What is the fuel price per liter? "))
    no_of_friends=int(input("What is the total number of friends splitting the bill? "))

    total_fuel=fuel_required(distance, fuel_average)
    total_tanks=full_tanks(capacity,total_fuel)
    remaining_req=extra_fuel(total_fuel, capacity)
    fuel_cost=total_cost(total_fuel, price)
    payment_per_person=pay_per_friend(no_of_friends, fuel_cost)

    print(f"The total fuel the trip requires {total_fuel:.2f} litres.")
    print(f"The completely full tanks of fuel you will need is {total_tanks}.")
    print(f"The extra fuel needed after those full tanks is {remaining_req:.2f} litres.")
    print(f"The total fuel cost is Rs {fuel_cost:.2f}.")
    print(f"The total amount each friend must pay is Rs {payment_per_person:.2f}.")

def fuel_required(distance, fuel_average):
    total_fuel=(distance/fuel_average)
    return total_fuel

def full_tanks(capacity,total_fuel):
    total_tanks=total_fuel/capacity
    return int(total_tanks)

def extra_fuel(total_fuel, capacity):
    remaining_req=total_fuel%capacity
    return remaining_req

def total_cost(total_fuel, price):
    fuel_cost=total_fuel*price
    return fuel_cost

def pay_per_friend(no_of_friends, fuel_cost):
    payment_per_person=fuel_cost/no_of_friends
    return payment_per_person

main()


