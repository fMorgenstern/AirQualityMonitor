import math

HUM_BASELINE = 40
GAS_WEIGHT = 0.75

def calculate_iaq(gas_resistance, gas_baseline, humidity):
    gas_log = math.log(gas_resistance)

    # adaptive baseline
    alpha = 0.001
    baseline = (1-alpha)*gas_baseline + alpha*gas_resistance

    # gas score
    ratio = gas_resistance / baseline
    gas_score = min(75, ratio * 75)
    if 40 <= humidity <= 60:
        hum_score = 25
    else:
        hum_score = max(0, 25 - abs(humidity - 50) * 0.5)

    total_score = gas_score + hum_score

    iaq = (100 - total_score) * 5

    print(f'IAQ: {iaq}\nnew baseline:{baseline}')
    print(f'gas score: {gas_score}\nhum score: {hum_score}\ntotal score: {total_score}')
    print(f'ratio: {ratio}')

gas = 300000

base = 340641.42
hum = 44
calculate_iaq(gas,base,hum)