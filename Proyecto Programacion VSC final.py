import math
print("Ecuacion EOQ")
D = float(input("Ingrese la demanda anual total (unidades de sacs por año): "))
Co = float(input("Ingrese el costo de realizar un pedido (costo por pedido):"))
Cm = float(input("Ingrese el costo de mantener en bodega (costo de unidad al año):"))
EOQ = math.sqrt((2 * D * Co) / Cm)
print("La Cantidad Economica de Pedido (EOQ) es: ", round(EOQ, 2))
print("Clasificacion de calidad ABC")
valor_anual=[]
i=0
while i<3:
    print("Materia Prima",i+1)
    V=float(input("Ingrese el valor unitario del producto: "))
    Q=float(input("Ingrese la cantidad anual del pedido por producto: "))
    valor_anual.append(V*Q)
    i+=1
productos=[("Materia Prima 1",valor_anual[0]),("Pateria Prima 2",valor_anual[1]),("Materia Prima 3",valor_anual[2])]
valor_total=sum(valor_anual)
porcentajes={
    productos[0][0]:(productos[0][1]/valor_total)*100,
    productos[1][0]:(productos[1][1]/valor_total)*100,
    productos[2][0]:(productos[2][1]/valor_total)*100
}
porcentaje_acumulado=0
print("Resultado de la Clasificacion ABC")
for producto in porcentajes:
    porcentaje_acumulado+=porcentajes[producto]
    if porcentaje_acumulado>=90:
        categoria="Alta (A)"
    elif porcentaje_acumulado>=80:
        categoria="Media (B)"
    else:
        categoria="Baja (C)"
    print(producto,"=",(porcentaje_acumulado),"Calidad",categoria)
