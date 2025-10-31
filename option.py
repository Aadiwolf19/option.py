import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Non-Liquid Option Algo Simulation", layout="centered")

st.title("💹 Non-Liquid Option Manipulation Simulation")

st.markdown("""
This Streamlit app demonstrates how a **non-liquid option market** can behave when an **algorithm**
acts as both buyer and seller.  

- The algo starts with a wide spread (buy @ 20, sell @ 80).  
- A human trader places a buy order slightly above the algo bid.  
- The algo keeps raising its bid to lure the human into chasing the price.  
- Once the human price exceeds **20% above the fair value (40)** → the algo sells to them.  
- Then the algo resets back to its wide spread, leaving the human holding at a loss.
""")

# --- Parameters ---
fair_price = st.number_input("Fair Price of Option", 20.0, 200.0, 40.0, 1.0)
initial_bid = st.number_input("Initial Algo Buy (Bid)", 0.0, fair_price, 20.0, 1.0)
initial_ask = st.number_input("Initial Algo Sell (Ask)", fair_price, 200.0, 80.0, 1.0)
human_start_bid = st.number_input("Human Starts Buying At", initial_bid + 1, fair_price, 21.0, 1.0)
human_chase_step = st.slider("Human Chase Step (per round)", 1, 10, 5)
spread = st.slider("Algo Spread Around Bid", 1, 20, 5)

# --- Simulation Logic ---
algo_bid = initial_bid
algo_ask = initial_ask
human_bid = human_start_bid

price_history = []
price_history.append((algo_bid, algo_ask, "Initial"))

# Algo + human interaction
while human_bid < 1.2 * fair_price:  # until 20% above fair price
    algo_bid = human_bid + 1
    algo_ask = algo_bid + spread
    price_history.append((algo_bid, algo_ask, "Algo Raises"))
    human_bid += human_chase_step

# Algo sells to human
sell_price = 1.2 * fair_price
price_history.append((sell_price, sell_price, "Algo Sells (to human)"))

# Algo resets
algo_bid = initial_bid
algo_ask = initial_ask
price_history.append((algo_bid, algo_ask, "Reset"))

# --- Display Table ---
st.subheader("📊 Simulation Steps")
st.table({
    "Step": [i for i in range(len(price_history))],
    "Action": [a for _, _, a in price_history],
    "Algo Bid": [b for b, _, _ in price_history],
    "Algo Ask": [a for _, a, _ in price_history],
})

# --- Visualization ---
bids = [b for b, _, _ in price_history]
asks = [a for _, a, _ in price_history]
steps = range(len(price_history))

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(steps, bids, 'g-o', label='Algo Bid')
ax.plot(steps, asks, 'r-o', label='Algo Ask')
ax.axhline(fair_price, color='blue', linestyle='--', label=f'Fair Price ({fair_price})')
ax.axhline(1.2 * fair_price, color='orange', linestyle=':', label=f'20% Above Fair ({1.2 * fair_price:.2f})')

ax.set_title("Non-Liquid Option Manipulation Simulation")
ax.set_xlabel("Step")
ax.set_ylabel("Price")
ax.legend()
ax.grid(True)

st.pyplot(fig)

# --- Outcome Summary ---
st.subheader("📉 Human Outcome")
st.markdown(f"""
- **Algo sold at:** {sell_price:.2f}  
- **Fair price:** {fair_price:.2f}  
- **Human immediate loss:** {sell_price - fair_price:.2f} per option  
""")

st.info("This illustrates how a manipulative algorithm can trap a trader in a thin market by faking liquidity.")
