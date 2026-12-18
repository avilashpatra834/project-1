
import itertools

def evaluate_gate(gate,inputs):
    if gate=="AND":
        return int(all(inputs))
    elif gate=="OR":
            return int(any(inputs))
    elif gate=="XOR":
            return int(sum(inputs) % 2 == 1)
    elif gate=="NAND":
            return int(not all(inputs))
    elif gate=="NOR":
            return int(not any(inputs))
    elif gate=="XNOR":
            return int(sum(inputs) % 2 == 0)
    else :
          return None


def truth_table(gate,num):
    #creating labales
    var_name=[chr(ord('A')+i) for i in range(num)]

    #creating headers
    header=" | ".join(var_name) + f" || {gate}"
    print('\n'+header)
    print("-"*len(header))

    #Generating all 2^N combination of 0 and 1
    for combo in itertools.product([0,1],repeat=num):
          output = evaluate_gate(gate,combo)
          row_inputs = " | ".join(str(bit) for bit in combo)
          print(f"{row_inputs} ||  {output}")



if __name__== "__main__":
    valid_gate=["AND","OR","NAND","NOR","XOR","XNOR"]
    print("available gates :",",".join(valid_gate))
    gate=input("Enter a logic gate : ").strip().upper()
    number=int(input("Enter number of inputs(eg 2 or 3): "))
    if gate not in valid_gate:
        print("wrong choice")
    else :
        if number < 2 or number > 5:
            print("Number should be >2 and <5 to be readable :")
        else :
            truth_table(gate,number)
            
