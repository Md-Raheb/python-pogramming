marks= { "raheb" : 50,
     "khateeb" : 90,
       "mahesh" : 76,
         "rambo" : 77,
           "peter parker" : 100  }
print (marks)

print (marks ["khateeb"])

print (marks.items())
print (marks .keys(), marks.values())
upd = marks.update({"rambo" : 55 })
print (marks)

print (marks.get("peter parker"))