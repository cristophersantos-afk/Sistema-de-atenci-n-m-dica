import tkinter as tk
from tkinter import messagebox

class Cola:
    def __init__(self):
        self.cola = []
        self.size = 0

    def vacia(self):
        return self.size == 0
    
    def insertar_cola(self, paciente):
        prioridad = {"Muy alta" : 1, "Alta" : 2, "Media" : 3, "Baja" : 4}
        i = 0
        for p in self.cola:
            if prioridad[paciente.gravedad] < prioridad[p.gravedad]:
                break
            i += 1
        self.cola.insert(i, paciente)  
        self.size += 1  
        return paciente.nombre
    
    def atender_cola(self):
        if self.vacia():
            return None 
        else:
            paciente_atendido = self.cola[0]
            self.cola = [self.cola[i] for i in range(1,self.size)]
            self.size -= 1
            return paciente_atendido.nombre
        
    def mostrar_cola(self):
        if self.vacia():
            return None
        else:
           return self.cola
    def mostrar_primero_cola(self):
        if self.vacia():
            return None
        else:
            return self.cola[0].nombre
        
class Paciente:
    
    def __init__(self, nombre, edad, urgencia, gravedad = 0):
        self.nombre = nombre
        self.edad = edad
        self.urgencia = urgencia
        self.gravedad = gravedad        

class Departamento:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cola = Cola()

class Sistema:
    def __init__(self):
        self.departamentos = {"General":Departamento("General")}   

    def agregar_departamento(self, nombre):
       self.departamentos[nombre] = Departamento(nombre)

    def agregar_paciente(self, nombre, edad, urgencia, gravedad, departamento):
        if departamento not in self.departamentos:
            return None
        else:
            paciente = Paciente(str(nombre), str(edad), str(urgencia), str(gravedad))
            agregado = self.departamentos[departamento].cola.insertar_cola(paciente)
            return agregado

    def atender_paciente(self, departamento):
        return self.departamentos[departamento].cola.atender_cola()
    
    def mostrar_pacientes(self, departamento):
        return self.departamentos[departamento].cola.mostrar_cola()
    
    def proximo_paciente(self, departamento):
        return self.departamentos[departamento].cola.mostrar_primero_cola()

    def calcular_tiempo():
        pass    



class Interfaz_gestion:
    
    def __init__(self, ventana):
        self.ventana = ventana
        self.sistema = Sistema()

        self.ventana.title("Sistema de atención médica")
        self.ventana.geometry("600x420")
        self.siempre_visible = tk.Label(ventana, text = "SISTEMA DE ATENCION MEDICA", font = ("Arial", 18)).pack()
        
        self.opciones = tk.Frame(ventana)
        self.frame_infinito = tk.Frame(self.opciones)
        
        self.opciones.pack()

        tk.Button(self.opciones, text = "Agregar nuevo paciente a la fila", command = self.formulario_agregar).pack()
        tk.Button(self.opciones, text = "Atender paciente", command = self.formulario_atender).pack()
        tk.Button(self.opciones, text = "Mostrar cola", command = self.mostrar_cola).pack()
        tk.Button(self.opciones, text = "Agregar departamento", command = self.agregar_departamento).pack()
        self.frame_infinito.pack(pady = 15)
        self.mostrar_siguiente()

    def regresar(self, frame):
        frame.destroy()
        self.opciones.pack()    
            
        
    def formulario_agregar(self):
        self.opciones.pack_forget()
        info = tk.Frame(self.ventana)
        info.pack()
        departamentos_actuales = list(self.sistema.departamentos.keys())
        tk.Label(info, text = "Nombre del paciente: ", font = ("Arial", 12)).grid(row=0, column=0, padx=5, pady=5)
        tk.Label(info, text = "Edad: ", font = ("Arial", 12)).grid(row=1, column=0, padx=5, pady=5)
        tk.Label(info, text = "Motivo: ", font = ("Arial", 12)).grid(row=2, column=0, padx=5, pady=5)
        tk.Label(info, text = "Departamento: ", font = ("Arial", 12)).grid(row=3, column=0, padx=5, pady=5)
        tk.Label(info, text = "Gravedad en que se encuentra: ", font = ("Arial", 12)).grid(row=4, column=0, padx=5, pady=5)
        
        entry_nombre = tk.Entry(info)
        entry_nombre.grid(row=0, column=1, padx=5, pady=5)
        entry_edad = tk.Entry(info)
        entry_edad.grid(row=1, column=1, padx=5, pady=5)
        entry_urgencia = tk.Entry(info)
        entry_urgencia.grid(row=2, column=1, padx=5, pady=5)

        departamento_elegido = tk.StringVar()
        departamento_elegido.set(departamentos_actuales[0]) 
        tk.OptionMenu(info, departamento_elegido, *departamentos_actuales).grid(row=3, column=1, pady=5 )

        niveles_gravedad = ["Muy alta", "Alta", "Media", "Baja"]
        entry_gravedad = tk.StringVar()
        entry_gravedad.set(niveles_gravedad[2])
        tk.OptionMenu(info, entry_gravedad, *niveles_gravedad).grid(row=4, column=1, padx=5, pady=5)

        def agregar_y_limpiar():
            
            if not entry_edad.get() or not entry_nombre.get() or not entry_urgencia.get():
                return messagebox.showinfo("Campos requeridos", "Tiene que llenar todos los campos")
            try:
                n = int(entry_edad.get())
                print(n)
            except:
                return messagebox.showerror("Error", "La edad debe ser un número") 
            if n < 0 or n > 120:
                return messagebox.showerror("Error", "La edad debe ser un numero valido")   
            msg = self.sistema.agregar_paciente(
                entry_nombre.get(),
                entry_edad.get(),
                entry_urgencia.get(),
                entry_gravedad.get(),
                departamento_elegido.get()
            )
            if msg:
                self.mostrar_siguiente() 
                messagebox.showinfo("Exito", f"Paciente {entry_nombre.get()} agregado con exito")
            else: 
                messagebox.showerror("Error", "No se pudo agregar al paciente")    
            self.opciones.pack()
            info.destroy()

        tk.Button(info, text = "Agregar", command = agregar_y_limpiar).grid(row = 5, column= 0, padx = 5)  
        tk.Button(info, text = "Cancelar", command = lambda: self.regresar(info), foreground = "red").grid(row = 5, column = 1)  

    def formulario_atender(self):

        self.opciones.pack_forget()
        formulario = tk.Toplevel()
       
        formulario.resizable(width = False, height = False)
        tk.Label(formulario, text = "Departamento: ", font = ("Arial", 12), ).grid(row = 0, column = 0, padx = 10, pady = 5)
        departamentos = list(self.sistema.departamentos.keys())
        seleccion = tk.StringVar()
        seleccion.set(departamentos[0])
        tk.OptionMenu(formulario, seleccion, *departamentos).grid(row = 0, column = 1, padx= 10, pady = 5 )

        def atender():
            
            msg = self.sistema.atender_paciente(seleccion.get())
            if msg:
                self.mostrar_siguiente()
                messagebox.showinfo("Exito", f"Paciente {msg} atendido")
            else:
                messagebox.showerror("Error", "La cola esta vacia")    
            formulario.destroy()
            self.opciones.pack()

        tk.Button(formulario, text = "Atender", command = atender).grid(row = 1, column = 0, columnspan = 2, pady = 10)
        tk.Button(formulario, text = "Regresar", command = lambda: (self.opciones.pack(), formulario.destroy()), foreground = "red").grid(row = 1, column = 1)
    def mostrar_cola(self):
        self.opciones.pack_forget()
        frame_pacientes = tk.Frame(ventana)
        frame_pacientes.pack()

        frame_lista = tk.Frame(ventana)
        frame_lista.pack()

        tk.Label(frame_pacientes, text = "Seleccione el departamento: ", font = ("Arial", 18)).pack()
        departamentos = list(self.sistema.departamentos.keys())
        seleccion = tk.StringVar()
        seleccion.set(departamentos[0])
        tk.OptionMenu(frame_pacientes, seleccion, *departamentos).pack(pady = 10)

        def mostrar():

            for widget in frame_lista.winfo_children():
                widget.destroy()
            pacientes = self.sistema.mostrar_pacientes(seleccion.get())
            if pacientes:
                tk.Label(frame_lista, text = f"Fila de pacientes {seleccion.get()}: ", font = ("Arial", 16), foreground = "Blue").pack(pady = 5)
                for i, paciente in enumerate(pacientes):
                    tk.Label(frame_lista, text = f"{i+1}-. {paciente.nombre}").pack(pady = 2)
            else: 
                messagebox.showerror("Error", "La cola esta vacia")       

        tk.Button(frame_pacientes, text = "Aceptar", command = mostrar).pack()  
        tk.Button(frame_pacientes, text = "Regresar", command = lambda: (self.regresar(frame_pacientes), self.regresar(frame_lista)), foreground = "green").pack(pady = 10)         

    def agregar_departamento(self):
        
        self.opciones.pack_forget()
        frame_departamento = tk.Toplevel(ventana)
        
        tk.Label(frame_departamento, text = "Nombre del departamento: ").grid(row = 0, column= 0)
        nombre_departamento = tk.Entry(frame_departamento)
        nombre_departamento.grid(row = 0, column = 1)
        
        def agregar():
            if nombre_departamento.get() == '' or nombre_departamento.get() == ' ':
                messagebox.showinfo("Mensaje", "Nombre invalido")
            else:
                self.sistema.departamentos[nombre_departamento.get()] = Departamento(nombre_departamento) 

            self.opciones.pack()
            frame_departamento.destroy()       

        tk.Button(frame_departamento, text = "Aceptar", command = agregar).grid(row = 2, columnspan = 2)          

    def mostrar_siguiente(self):    

        def mostrar():
            for widget in self.frame_infinito.winfo_children():
                widget.destroy()
            departamentos = list(self.sistema.departamentos.keys())
            tk.Label(self.frame_infinito, text = "Próximos en la cola:").pack()
            for departamento in departamentos:
                nombre = self.sistema.proximo_paciente(departamento)
                if nombre is None:
                    return
                tk.Label(self.frame_infinito, text = f"Departamento: {departamento}   : {nombre}").pack()

        mostrar()

   
             
if __name__ == "__main__" :
    ventana = tk.Tk()
    app = Interfaz_gestion(ventana)
    ventana.mainloop()




                    


