def main():
    try:
        a1 = float(entry_diameter1.get())
        b1 = float(entry_quantity1.get())
        c1 = float(entry_price1.get())
        a2 = float(entry_diameter2.get())
        b2 = float(entry_quantity2.get())
        c2 = float(entry_price2.get())

        area1 = ((0.5 * a1) ** 2 * 3.14) * b1
        total1 = c1 * b1
        price1_cm2 = total1 / area1

        area2 = ((0.5 * a2) ** 2 * 3.14) * b2
        total2 = c2 * b2
        price2_cm2 = total2 / area2

        total_area1_var.set(f"{area1:.2f}")
        total_price1_var.set(f"{total1:.2f}")
        price_cm21_var.set(f"{price1_cm2:.4f}")

        total_area2_var.set(f"{area2:.2f}")
        total_price2_var.set(f"{total2:.2f}")
        price_cm22_var.set(f"{price2_cm2:.4f}")

        # condition colouring
        if price1_cm2 < price2_cm2:
            price_cm21_lbl.configure(fg_color="#02cc10")  
            price_cm22_lbl.configure(fg_color="#cc0202")  
        elif price1_cm2 > price2_cm2:
            price_cm21_lbl.configure(fg_color="#cc0202")
            price_cm22_lbl.configure(fg_color="#02cc10")
        else:
            price_cm21_lbl.configure(fg_color="#fa6705")  
            price_cm22_lbl.configure(fg_color="#fa6705")

    except Exception as e:
        total_area1_var.set("Error!")
        total_price1_var.set("Error!")
        price_cm21_var.set("Error!")
        total_area2_var.set("Error!")
        total_price2_var.set("Error!")
        price_cm22_var.set("Error!")
