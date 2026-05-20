
# Darwin Gamarra Polo
# Grupo:213022_27
# Programa:Fundamentos de programacion
# Código Fuente: autoría propia

#----------------//-------------------//
#----------------//-------------------//

menu = [
    ["Hamburguesa Clásica", "Comida", 12000],
    ["Papas Supremas", "Comida", 8500],
    ["Jugo Natural", "Bebidas", 4500],
    ["Cerveza Artesanal", "Bebidas", 9500],
    ["Volcán de Chocolate", "Postres", 7000],
    ["Helado de Vainilla", "Postres", 4000]
]

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final aplicando un 15% de descuento si el producto
    pertenece a la categoría objetivo y supera el umbral de precio.
    """
    nombre, categoria, precio_base = producto
    
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
        
    return precio_final

CATEGORIA_PROMO = "Bebidas"
UMBRAL_PROMO = 5000

# 
print(f"--- MENÚ CON PROMOCIÓN APLICADA (${CATEGORIA_PROMO} > ${UMBRAL_PROMO}) ---")
print(f"{'Producto':<25} | {'Categoría':<10} | {'Precio Base':<12} | {'Precio Final':<12}")
print("-" * 68)

for producto in menu:
    nombre, categoria, precio_base = producto
    
    precio_final = calcular_precio_final(producto, CATEGORIA_PROMO, UMBRAL_PROMO)
    
    print(f"{nombre:<25} | {categoria:<10} | ${precio_base:<11,.0f} | ${precio_final:<11,.0f}")
