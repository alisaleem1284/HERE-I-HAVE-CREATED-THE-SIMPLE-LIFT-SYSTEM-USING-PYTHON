current_floor = 1

while True:
    button = input("press 0 to call the lift:")

    if button != "0":
        print("other opertaing button are not in working \ntill now only press(0) to call the lift:")

    def func1():
        print("lift is coming")
        print(":door opening:")
        print("available  floor (1,20)")

    def func2():
        print(":door is closing:")
        # func1()

    if button == "0":
            func1()
            try:
                num = int(input("select the floor you want to go: "))
            except ValueError:
                print("press the valid floor between (1,20):")
                continue
            func2()
            # lift going up code
            if 1 <= num <= 20:
                if num > current_floor:
                    print("lift is going up")
                    for f in range(current_floor +1 , num +1):
                        print(f"floor: {f}...")
                    print(f"lift reached at floor {num}.\ndoor opening:")
                # lift going down code 
                elif num < current_floor:
                    print("lift is going down...")
                    for f in range(current_floor -1,num -1,-1):
                        print(f"floor:{f}...")
                    print(f"lift reach to floor:{num}.\n:door opening:")

                else:
                    print(f"lift is already at floor:{current_floor}.\n:door opening:")
                current_floor = num

                



