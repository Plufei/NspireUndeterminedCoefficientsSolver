def sort_key(var):
    letter = var[0]
    num = int(var[1:]) if len(var)>1 and var[1:].isdigit() else 0
    return (letter, -num)

def simplify_coeffs(coeffs):
    var_sums = {}
    for c in coeffs:
        parts = c.split('*')
        if len(parts) == 1:
            if c.startswith("-"):
                num, var = -1.0, c[1:]
            else:
                num, var = 1.0, c
        else:
            num, var = float(parts[0]), parts[1]
        
        if var not in var_sums:
            var_sums[var] = 0.0
        var_sums[var] += num
    
    res = []
    # Sort vars: A before B, higher index first
    for var in sorted(var_sums.keys(), key=sort_key):
        num = var_sums[var]
        if abs(num) < 1e-9: continue # Handle floating point zero
        if int(num) == num: num = int(num)
        
        if num == 1: res.append(var)
        elif num == -1: res.append("-" + var)
        else: res.append(str(num) + "*" + var)
    return res

def format_mult(factor, c):
    parts = c.split('*')
    if len(parts) == 1:
        if c.startswith("-"): num, var = -1.0, c[1:]
        else: num, var = 1.0, c
    else:
        num, var = float(parts[0]), parts[1]
        
    new_num = factor * num
    if abs(new_num) < 1e-9: return "0"
    if int(new_num) == new_num: new_num = int(new_num)
    
    if new_num == 1: return var
    if new_num == -1: return "-" + var
    return str(new_num) + "*" + var

def add_to_dict(d, k, is_sin, val):
    if val == "0": return
    key = (k, is_sin)
    if key not in d: d[key] = []
    d[key].append(val)

def differentiate(y_dict, a, b):
    new_dict = {}
    for (k, is_sin), coeffs in y_dict.items():
        for c in coeffs:
            # Rule 1: Power Rule
            if k > 0:
                add_to_dict(new_dict, k-1, is_sin, format_mult(k, c))
            # Rule 2: Exponential Rule
            if a != 0:
                add_to_dict(new_dict, k, is_sin, format_mult(a, c))
            # Rule 3: Trig Rule (Chain Rule)
            if b != 0:
                if is_sin:
                    add_to_dict(new_dict, k, False, format_mult(b, c))
                else:
                    add_to_dict(new_dict, k, True, format_mult(-b, c))
                    
    # Simplify the grouped terms
    simplified_dict = {}
    for key, coeffs in new_dict.items():
        simped = simplify_coeffs(coeffs)
        if simped:
            simplified_dict[key] = simped
    return simplified_dict

def format_term(coeffs, k):
    c_str = " + ".join(coeffs).replace("+ -", "- ")
    if len(coeffs) > 1: c_str = "(" + c_str + ")"
    
    if k == 0: return c_str
    elif k == 1: x_str = "x"
    else: x_str = "x^" + str(k)
    
    if c_str == "1": return x_str
    if c_str == "-1": return "-" + x_str
    return c_str + "*" + x_str

def format_dict(d, a, b):
    if not d: return "0"
    max_k = max([k for k, _ in d.keys()])
    
    cos_parts, sin_parts = [], []
    for k in range(max_k, -1, -1):
        if (k, False) in d: cos_parts.append(format_term(d[(k, False)], k))
        if (k, True) in d: sin_parts.append(format_term(d[(k, True)], k))
            
    cos_poly = " + ".join(cos_parts).replace("+ -", "- ")
    sin_poly = " + ".join(sin_parts).replace("+ -", "- ")
    
    b_str = str(b) if int(b) != b else str(int(b))
    if b_str == "1": b_str = "x"
    elif b_str == "-1": b_str = "-x"
    else: b_str = b_str + "*x"
    
    trig_terms = []
    if cos_poly:
        if b == 0: trig_terms.append(cos_poly)
        else:
            if len(cos_parts) > 1: trig_terms.append("(" + cos_poly + ")*cos(" + b_str + ")")
            else: trig_terms.append(cos_poly + "*cos(" + b_str + ")")
    if sin_poly:
        if len(sin_parts) > 1: trig_terms.append("(" + sin_poly + ")*sin(" + b_str + ")")
        else: trig_terms.append(sin_poly + "*sin(" + b_str + ")")
            
    core = " + ".join(trig_terms).replace("+ -", "- ")
    if not core: return "0"
    
    if a != 0:
        a_str = str(a) if int(a) != a else str(int(a))
        if a_str == "1": a_str = "x"
        elif a_str == "-1": a_str = "-x"
        else: a_str = a_str + "*x"
        
        if len(trig_terms) > 1: return "e^(" + a_str + ") * (" + core + ")"
        return "e^(" + a_str + ") * " + core
    
    return core

def create_initial(n, a, b, s):
    y_dict = {}
    if n < 0: return y_dict
    for i in range(n, -1, -1):
        k = i + s
        add_to_dict(y_dict, k, False, "A" + str(i))
        if b != 0: add_to_dict(y_dict, k, True, "B" + str(i))
    return y_dict

def run():
    print("---------------------------------")
    print("Term format: x^n * e^(a*x) * cos(b*x)")
    try:
        n = int(input("1. Highest power of x (n): "))
        a = float(input("2. Exponential coeff (a): "))
        b = float(input("3. Trig frequency (b): "))
        s = int(input("4. Root multiplicity (s): "))
    except ValueError:
        print("Invalid input. Please enter numbers.")
        return

    # Generate solution and derivatives
    y0 = create_initial(n, a, b, s)
    y1 = differentiate(y0, a, b)
    y2 = differentiate(y1, a, b)
    
    print("\n--- Solution & Derivatives ---")
    print("y   =", format_dict(y0, a, b))
    print("\ny'  =", format_dict(y1, a, b))
    print("\ny'' =", format_dict(y2, a, b))
    print("---------------------------------")

# Main loop
while True:
    run()
    cont = input("\nFind another? (y/n): ")
    if cont.lower() != 'y':
        break
