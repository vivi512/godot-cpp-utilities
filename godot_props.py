#Input - MODIFY HERE
cname = "ClassName"
doth_str = """        float var_1 = 1.0f;
        float var_2 = 2.0f;
"""


#Remove empty lines
doth_str.split('\n')
doth_list = [line for line in doth_str.split('\n') if line.strip()]

h_str = ""
cpp_str = ""
methods_str = ""
props_str = ""

struct_prefix = ""
struct_variablename = ""

#for each line
for line in doth_list:
    line_str:str = line
    line = line.replace("\t","").replace("    ","")
    line = line.split(" ")


    if(line_str.startswith("struct ")):
        struct_prefix = line_str.split(" ")[1]
        struct_variablename = struct_prefix+"Struct"
        continue
    elif line_str.startswith("};"):
        struct_prefix = ""
        struct_variablename = ""
        continue

    t = line[0] #type
    v = line[1].replace(";","") #variable

    get_name = "get_"+struct_prefix+v+"()"
    set_name = "set_"+struct_prefix+v+"("+t+" in_"+struct_prefix+v+")"

    if struct_prefix == "":
        h_str += f"\t{t} {get_name};\n\tvoid {set_name};\n\n"
        cpp_str += f"""{t} {cname}::{get_name} {{
    return {v};
}}
"""
        cpp_str += f"""void {cname}::{set_name} {{
    {v} = in_{v};
}}
"""
    else:
        h_str += f"\t{t} {get_name};\n\tvoid {set_name};\n\n"
        cpp_str += f"""{t} {cname}::{get_name} {{
    return {struct_variablename}.{v};
}}
"""
        cpp_str += f"""void {cname}::{set_name} {{
    {struct_variablename}.{v} = in_{struct_prefix}{v};
}}
"""
        
    methods_str += f"ClassDB::bind_method(D_METHOD(\"get_{struct_prefix}{v}\"), &{cname}::get_{struct_prefix}{v});\n"
    methods_str += f"ClassDB::bind_method(D_METHOD(\"set_{struct_prefix}{v}\", \"{v}\"), &{cname}::set_{struct_prefix}{v});\n"

    variant_name = t.upper()
    if variant_name == "NODEPATH":
        variant_name = "NODE_PATH"

    if(variant_name.startswith("REF")):
        props_str += f"ADD_PROPERTY(PropertyInfo(Variant::OBJECT, \"{v}\", PROPERTY_HINT_RESOURCE_TYPE, \"{t.replace("Ref<","").replace(">","")}\"), \"set_{struct_prefix}{v}\", \"get_{struct_prefix}{v}\");\n"
    elif(variant_name.startswith("TYPEDARRAY<")):
        props_str += f"ADD_PROPERTY(PropertyInfo(Variant::ARRAY, \"{v}\", PROPERTY_HINT_ARRAY_TYPE, \"{t.replace("TypedArray<","").replace(">","")}\"), \"set_{struct_prefix}{v}\", \"get_{struct_prefix}{v}\");\n"
    else:
        props_str += f"ADD_PROPERTY(PropertyInfo(Variant::{variant_name}, \"{v}\"), \"set_{struct_prefix}{v}\", \"get_{struct_prefix}{v}\");\n"
    
print("\n\n")
print(h_str)
print("\n##################\n\n")
print(cpp_str)
print("\n##################\n\n")
print(methods_str)
print(props_str)