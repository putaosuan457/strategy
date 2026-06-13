
from market.auto_email import send_email

def send_email_GLD_GDX_daily(trade_date,residual,cum_residual,cum_residual_days):
    subject = f"📊 数据更新 - {trade_date}"

    if cum_residual > 0:
        side = "sell"
        direction_text = "方向：做空"
    else:
        side = "buy"
        direction_text = "方向：做多"

    body = "\n".join([
        "近期黄金残差波动较大，可以关注最近行情",
        "",
        f"交易日期: {trade_date}",
        "",
        f"残差: {residual:.2%}",
        f"累计残差: {cum_residual:.2%}",
        f"连续天数: {cum_residual_days}天",
        "",
        direction_text
    ])

    send_email(subject, body)

def send_email_SLV_SIL_daily(trade_date,residual,cum_residual,cum_residual_days):
    subject = f"📊 数据更新 - {trade_date}"

    if cum_residual > 0:
        side = "sell"
        direction_text = "方向：做空"
    else:
        side = "buy"
        direction_text = "方向：做多"

    body = "\n".join([
        "近期白银残差波动较大，可以关注最近行情",
        "",
        f"交易日期: {trade_date}",
        "",
        f"残差: {residual:.2%}",
        f"累计残差: {cum_residual:.2%}",
        f"连续天数: {cum_residual_days}天",
        "",
        direction_text
    ])

    send_email(subject, body)


def send_email_GLD_GDX_weekly(trade_date, close_price, ma_20w, std_dev):

    z_score = (close_price - ma_20w) / std_dev

    upper_1 = ma_20w + std_dev
    upper_2 = ma_20w + 2 * std_dev

    lower_1 = ma_20w - std_dev
    lower_2 = ma_20w - 2 * std_dev

    if z_score >= 2:
        position = "位于 +2σ 以上"

    elif z_score >= 1:
        position = "位于 +1σ ~ +2σ"

    elif z_score >= 0:
        position = "位于 MA ~ +1σ"

    elif z_score >= -1:
        position = "位于 -1σ ~ MA"

    elif z_score >= -2:
        position = "位于 -2σ ~ -1σ"

    else:
        position = "位于 -2σ 以下"

    body = f"""
GLD / GDX Weekly Signal

日期: {trade_date}

当前价格: {close_price:.2f}
20周均线: {ma_20w:.2f}
标准差: {std_dev:.2f}

当前布林位置:
{position}

Z-Score:
{z_score:.2f}

含义:
当前价格位于距离20周均线 {abs(z_score):.2f} 倍标准差处

布林线:
+2σ : {upper_2:.2f}
+1σ : {upper_1:.2f}
MA   : {ma_20w:.2f}
-1σ : {lower_1:.2f}
-2σ : {lower_2:.2f}
"""
    send_email(
        subject=f"GLD/GDX Weekly Signal - {trade_date}",
        contents=body
    )