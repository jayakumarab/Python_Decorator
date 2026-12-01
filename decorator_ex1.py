def code_decorator(func):
  def wrapper():
    print("program started")
    func()
    print("program excuted successfully")
  retrun wrapper
@code_decorator()
def code():
 a= 10
 b= 20
 print(a+b)
code()
