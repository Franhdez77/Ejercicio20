recommendation= {"dog":"recommend dry balanced dog food with high protein", 
                 "cat":"Give cat food specially formulated with taurine",
                 "rabbit":"Fresh hay and special rabbit pellets are ideal"}

Type_pet=(input("What is the animal? ")).lower()

print(recommendation.get(Type_pet,"I dont have information about this animal"))

    

