#aapko kam krna hai cpu se threshold lo
#current cpu usage pata kro
#agar CPU usage threshold se jyada hai to email kardo
import psutil
def check_cpu_threshold():
    cpu_threshold= int(input("enter cpu threshold: "))

    current_cpu =psutil.cpu_percent(interval=1)
    print("current cpu percentage: ", current_cpu)


    if current_cpu> cpu_threshold:
     print("email has been sent ..")
    else:
     print("cpu is in safe state")

check_cpu_threshold()
