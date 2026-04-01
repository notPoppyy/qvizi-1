
class TaskManager:
    def __init__(self):
        self.taskList = []

    def checkTask(self, task):
        print("Task check")
        if len(self.taskList) == 0:
            print("task with ident does not exist")
            return True
        for i in self.taskList:
            if i.ident == task.ident:
                print("task with ident already exists")
                return False
            else:
                print("task with ident does not exist")
                return True
        return None
    def addTask(self, task):
        if self.checkTask(task):
            self.taskList.append(task)
            print("Task add")

    def delTask(self, task):
        for i in self.taskList:
            if i.ident == task.ident:
                self.taskList.remove(task)

    def markTask(self, ident):
        for i in self.taskList:
            if i.ident == ident:
                i.setStatus(True)
        print("status changed")

    def TaskAmount(self):
        gen = [i for i in self.taskList if i.status == True]
        print("Finished tasks amount: " + str(len(gen)))
        print("UnFinished tasks amount: " + str(len(self.taskList) - len(gen)))

class Task:
    def __init__(self, ident, status, priority):
        self.ident = ident
        self.status = False
        self.priority = priority

    def setTaskPriority(self, priority):
        if 1 <= priority <= 5:
            self.priority = priority
        else:
            print("Priority must be between 1 and 5")


    def getTaskPriority(self):
        return self.priority

    def setStatus(self, status):
        self.status = status

    def getIdent(self):
        return self.ident


taskMan = TaskManager()
task1 = Task(1, True, 1)
task2 = Task(2, False, 2)
task3 = Task(3, True, 3)
taskMan.addTask(task1)
taskMan.addTask(task2)
taskMan.addTask(task3)
taskMan.TaskAmount()


