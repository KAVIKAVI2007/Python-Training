queue = ["Ravi", "Meena", "Karan"]
queue.append("Asha")      
queue.insert(0, "Divya")  
served = queue.pop(0)     
queue.remove("Meena")     
print("Served:", served)
print("Still waiting:", queue)
