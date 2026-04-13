class Car:
    def __init__(self,brand,model,year,engine_type='gasoline'):
        self.brand = brand
        self.model = model
        self.year = year
        self.engine_type = engine_type
        self.components = [] #初始化为空列表
        self.specs = {}  #初始化为空字典

#初始化对象时设置属性
car1 = Car('Toyota','Carmy',2025,'hybrid')
print(f'{car1.brand} {car1.model} - {car1.engine_type}')
