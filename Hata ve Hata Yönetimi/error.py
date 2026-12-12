# error 
#int("1a2")     => ValueError
#print(10/0)    => ZeroDivisionError
#print("denem"e) => SyntaxError

# error handling
# try:
#     x= int(input("x:"))
#     y= int(input("y:"))
#     print(x/y)
# except (ZeroDivisionError,ValueError) as e:
#     print("Yanlış bilgi girdiniz")
#     print(e)

# except  ZeroDivisionError:
#     print("y için 0 girilemez")W
# except ValueError:
#     print("x ve y sözel değer girilemez")

# try:
#     x= int(input("x:"))
#     y= int(input("y:"))
#     print(x/y)
# except:
#     print("Yanlış bilgi girdiniz")
while True:
    try:
        x= int(input("x:"))
        y= int(input("y:"))
        print(x/y)
    except Exception as ex:
        print("Yanlış bilgi girdiniz",ex)
    else:
        break
    finally:
        print("Try except sonlandı")    
