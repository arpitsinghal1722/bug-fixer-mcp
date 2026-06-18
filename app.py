try:

    a = 10 / 0

except Exception as e:

    with open("logs/error.log","a") as f:

        f.write(str(e)+"\n")


try:

    arr=[1,2,3]

    print(arr[10])

except Exception as e:

    with open("logs/error.log","a") as f:

        f.write(str(e)+"\n")


print("Errors Generated")