import argparse
def consumption(start: float,end: float) -> float:
    if start<0 or end<start: raise ValueError("Invalid meter interval; check for reset")
    return end-start
def cost(kwh: float,rate: float) -> float:
    if min(kwh,rate)<0: raise ValueError("Negative input")
    return round(kwh*rate,2)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("start",type=float);p.add_argument("end",type=float);p.add_argument("--rate",type=float,default=8)
    a=p.parse_args();kwh=consumption(a.start,a.end)
    print({"kwh":kwh,"cost":cost(kwh,a.rate)})
if __name__=="__main__": main()
