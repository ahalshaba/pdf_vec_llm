class MetaSingleton(type):
    _instances ={}
    #kwargs rassemble plusieurs parametres dans un document json
    #args rassemble plusieurs parametres dans une liste de parametres
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(MetaSingleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]