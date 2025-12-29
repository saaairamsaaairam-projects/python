import random as r
print("random:",r.random())
print("randint:",r.randint(1,1000))
print("randrange:",r.randrange(1,20,2))
print("uniform:",r.uniform(1,100))
ll = ["sai","pavan","bhaswanth","rakesh","sai"]
print("choice:",r.choice(ll))
r.shuffle(ll)
print("shuffle: ",ll)
print("sample:",r.sample(ll,2))
print("choices:",r.choices(ll,k=2))
for i in range(2):
    r.seed(245)
    print(r.randint(1,300))
