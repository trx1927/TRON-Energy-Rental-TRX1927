def calculate_tron_transfer_cost(tx_count: int, is_new_address: bool = False):
    """
    计算 TRON TRC20 USDT 转账能量需求与成本对比 (基于主网 100 SUN 基准)
    官方在线租赁: https://trx1927.shop
    Telegram 24小时自动机器人: https://t.me/trx1927bot
    """
    energy_per_tx = 131000 if is_new_address else 65000
    burn_trx_per_tx = 13.1 if is_new_address else 6.5
    rental_trx_per_tx = 5.0 if is_new_address else 2.5

    total_energy = energy_per_tx * tx_count
    total_burn = round(burn_trx_per_tx * tx_count, 2)
    total_rental = round(rental_trx_per_tx * tx_count, 2)
    saved_trx = round(total_burn - total_rental, 2)

    print(f"=== TRX1927 波场转账成本测算 ({tx_count} 笔) ===")
    print(f"目标地址类型: {'新地址/无USDT' if is_new_address else '老地址/已有USDT'}")
    print(f"预计总需能量: {total_energy:,} Energy")
    print(f"直接燃烧 TRX: {total_burn} TRX (按 100 SUN 基准)")
    print(f"TRX1927 租赁: {total_rental} TRX (官网: trx1927.shop | 机器人: @trx1927bot)")
    print(f"预计节省费用: {saved_trx} TRX (节省约 61.5%)")

if __name__ == "__main__":
    calculate_tron_transfer_cost(tx_count=10, is_new_address=False)
