# class Animals:
#     animal_counts = 1500000000
# class Dogs(Animals):
#     pass
# class Cats(Animals):
#     animal_counts = 600000000
#
#
# cat1=Cats()
# dog1=Dogs()
# print(cat1.animal_counts)
# print(dog1.animal_counts)

# class Animals:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def talk(self):
#         print(f"{self.name} cries")
#
#     def species(self):
#         print(f"{self.name} has lots of species")
#
#
# class Dogs(Animals):
#     def bark(self):
#         print(f"{self.name} barks")
#
#     def dog_breeds(self):
#         print(f"{self.name} has dog species")
#
# class Cats(Animals):
#     def meow(self):
#         print(f"{self.name} meows")
#
#     def cat_breeds(self):
#         print(f"{self.name} has cat species")
#
# dog1=Dogs("Max", 4)
# cat1=Cats("Bella", 5)
#
# dog1.species()
# dog1.talk()
#
# cat1.species()
# cat1.talk()
#
# dog1.bark()
# dog1.dog_breeds()
#
# cat1.meow()
# cat1.cat_breeds()
#
#

# class Animals:
#     animal_counts = 1500000000
#     hunts = 921380023000 #This won't count because dogs and cats have their hunts. So this is just useless. But if we haven't writen the hunts in classes, then this will be shown.
# class Dogs(Animals):
#     hunts = 53
# class Cats(Animals):
#     hunts = 57
#
#
# cat1=Cats()
# dog1=Dogs()
#
# print(cat1.hunts)
# print(dog1.hunts)

# class Animals:
#     animal_count = 860000000
#     hunts = 75000000000
#     cries = "Cries" #no specific word that animals make sound.
# class Cats(Animals):
#     cries = "Meow"
# class BengalCats(Cats):
#     hunts =  6800000
#     def __init__(self):
#         print(self.animal_count)
#         print(self.hunts)
#         print(self.cries)
#
# bengal_cat1=BengalCats()

# class Cat:
#     def __init__(self):
#         print("Cats!")
#
# class Cat_Is_Wonderful(Cat):
#     def __init__(self):
#         super().__init__()
#         print("Are Wonderful!")
#
# Text1 = Cat_Is_Wonderful()

# class Animals:
#     animal_counts = 6*1000*1000
#     def __init__(self):
#         self.animal_counts = 10 * 1000 * 1000
#
# class Dogs(Animals):
#     def __init__(self):
#         print(self.animal_counts)
#         super().__init__()
#         print(self.animal_counts)
#         print(super().animal_counts)
#
# dog1 = Dogs()

# class Animals:
#     def about(self):
#         print("I make sounds from my mouth")
#
#     def about_itself(self):
#         print("I hunt other animals.")
#
# class Cats(Animals):
#     def about_itself(self):
#         print("I hunt brats and rats.")
#
# class BengalCats(Cats):
#     def __init__(self):
#         super().about()
#         super().about_itself()
#
# bengal_cat1=BengalCats()

# class Animals:
#     # def hunts(self):
#     #     print("Hunt counts are over 900 million.")
#
#     def __init__(self, shouts,*args,**kwargs):
#         super().__init__(*args,**kwargs)
#         self.shouts = shouts
#         self.cries = "Makes sounds"
#
#
# class Cats:
#     # def animal_counts(self):
#     #     print("There are 1.5 million of me.")
#
#     def __init__(self,*args,**kwargs):
#         super().__init__(*args,**kwargs)
#         self.species = "Less than a million"
#
#
#
# class BengalCats(Cats,Animals):
#     def about_cat(self):
#         print(self.cries)
#         print(self.shouts)
#         print(self.species)
#
# cat1=BengalCats(shouts="Meow")
# cat1.about_cat()