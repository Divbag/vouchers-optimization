import sys
from pulp import *
import math
from collections import Counter


# ===================== HARDCODED DATA =====================

customers = {
    'C001_2026-01-01': {
        'product_a_qty': 50, 'product_a_price': 12, 'product_a_transport': 1.5,
        'product_b_qty': 30, 'product_b_price': 18, 'product_b_transport': 2,
    },
    'C002_2026-01-01': {
        'product_a_qty': 75, 'product_a_price': 12, 'product_a_transport': 1.75,
        'product_b_qty': 0, 'product_b_price': 0, 'product_b_transport': 0,
    },
    'C001_2026-01-02': {
        'product_a_qty': 100, 'product_a_price': 12.5, 'product_a_transport': 1.6,
        'product_b_qty': 50, 'product_b_price': 18.5, 'product_b_transport': 2.1,
    },
    'C003_2026-01-02': {
        'product_a_qty': 40, 'product_a_price': 12.5, 'product_a_transport': 1.5,
        'product_b_qty': 60, 'product_b_price': 18.5, 'product_b_transport': 2.2,
    },
}

retailers = {
    'R001_2026-01-01': {
        'product_a_qty': 240, 'product_a_price': 9, 'product_a_transport': 0.8,
        'product_b_qty': 180, 'product_b_price': 14, 'product_b_transport': 1.2,
    },
    'R002_2026-01-01': {
        'product_a_qty': 120, 'product_a_price': 9, 'product_a_transport': 1,
        'product_b_qty': 100, 'product_b_price': 14, 'product_b_transport': 1.4,
    },
    'R001_2026-01-02': {
        'product_a_qty': 240, 'product_a_price': 9.2, 'product_a_transport': 0.85,
        'product_b_qty': 180, 'product_b_price': 14.2, 'product_b_transport': 1.25,
    },
    'R003_2026-01-02': {
        'product_a_qty': 360, 'product_a_price': 9.2, 'product_a_transport': 0.9,
        'product_b_qty': 0, 'product_b_price': 0, 'product_b_transport': 0,
    },
}

distributors = {
    'D001_2026-01-01': {
        'date': '2026-01-01',
        'distributor_id': 'D001',

        'product_a_qty': 480,
        'product_a_price': 7.5,
        'product_a_transport': 0.5,

        'product_b_qty': 360,
        'product_b_price': 11.5,
        'product_b_transport': 0.75,
    },

    'D002_2026-01-01': {
        'date': '2026-01-01',
        'distributor_id': 'D002',

        'product_a_qty': 0,
        'product_a_price': 7.5,
        'product_a_transport': 0.6,

        'product_b_qty': 180,
        'product_b_price': 11.5,
        'product_b_transport': 0.85,
    },

    'D001_2026-01-02': {
        'date': '2026-01-02',
        'distributor_id': 'D001',

        'product_a_qty': 0,
        'product_a_price': 7.7,
        'product_a_transport': 0.55,

        'product_b_qty': 540,
        'product_b_price': 11.8,
        'product_b_transport': 0.8,
    },

    'D003_2026-01-02': {
        'date': '2026-01-02',
        'distributor_id': 'D003',

        'product_a_qty': 360,
        'product_a_price': 7.7,
        'product_a_transport': 0.6,

        'product_b_qty': 240,
        'product_b_price': 11.8,
        'product_b_transport': 0.9,
    },
}

# ===================== PARAMETERS =====================

CARTON_SIZE = 24


# ============================================================
# GENERIC BOUNDS
# ============================================================

BOTTLE_LOW, BOTTLE_HIGH = 10, 25
CARTON_LOW, CARTON_HIGH = 20, 40


# ============================================================
# OVERALL SUM CONSTRAINTS
# ============================================================

BOTTLE_SUM_MIN, BOTTLE_SUM_MAX = 300, 100000
CARTON_SUM_MIN, CARTON_SUM_MAX = 600, 500000

TOTAL_SUM_MIN, TOTAL_SUM_MAX = 900, 500000


# ============================================================
# CUSTOMER BOTTLE VOUCHER BOUNDS
# ============================================================

Customer_BOTTLE_A_LOW = 10
Customer_BOTTLE_A_HIGH = 15

SumCustomer_BOTTLE_A_LOW = 10
SumCustomer_BOTTLE_A_HIGH = 15000000

Customer_BOTTLE_B_LOW = 14
Customer_BOTTLE_B_HIGH = 20

SumCustomer_BOTTLE_B_LOW = 14
SumCustomer_BOTTLE_B_HIGH = 200000


# ============================================================
# RETAILER BOTTLE VOUCHER BOUNDS
# ============================================================

RETAILER_BOTTLE_A_LOW = 10
RETAILER_BOTTLE_A_HIGH = 15

SumRETAILER_BOTTLE_A_LOW = 10
SumRETAILER_BOTTLE_A_HIGH = 150000

RETAILER_BOTTLE_B_LOW = 14
RETAILER_BOTTLE_B_HIGH = 20

SumRETAILER_BOTTLE_B_LOW = 14
SumRETAILER_BOTTLE_B_HIGH = 2000000


# ============================================================
# DISTRIBUTOR BOTTLE VOUCHER BOUNDS
# ============================================================

DISTRIBUTOR_BOTTLE_A_LOW = 10
DISTRIBUTOR_BOTTLE_A_HIGH = 15

SumDISTRIBUTOR_BOTTLE_A_LOW = 10
SumDISTRIBUTOR_BOTTLE_A_HIGH = 1500000

DISTRIBUTOR_BOTTLE_B_LOW = 14
DISTRIBUTOR_BOTTLE_B_HIGH = 20

SumDISTRIBUTOR_BOTTLE_B_LOW = 140
SumDISTRIBUTOR_BOTTLE_B_HIGH = 200000


# ============================================================
# RETAILER CARTON VOUCHER BOUNDS
# ============================================================

RETAILER_CARTON_A_LOW = 20
RETAILER_CARTON_A_HIGH = 27

SumRETAILER_CARTON_A_LOW = 20
SumRETAILER_CARTON_A_HIGH = 3500000

RETAILER_CARTON_B_LOW = 30
RETAILER_CARTON_B_HIGH = 40

SumRETAILER_CARTON_B_LOW = 30
SumRETAILER_CARTON_B_HIGH = 400000


# ============================================================
# DISTRIBUTOR CARTON VOUCHER BOUNDS
# ============================================================

DISTRIBUTOR_CARTON_A_LOW = 20
DISTRIBUTOR_CARTON_A_HIGH = 35

SumDISTRIBUTOR_CARTON_A_LOW = 20
SumDISTRIBUTOR_CARTON_A_HIGH = 3500000

DISTRIBUTOR_CARTON_B_LOW = 30
DISTRIBUTOR_CARTON_B_HIGH = 40

SumDISTRIBUTOR_CARTON_B_LOW = 30
SumDISTRIBUTOR_CARTON_B_HIGH = 400000


# ============================================================
# SECONDARY OBJECTIVE WEIGHT
# ============================================================

LAMBDA_WEIGHT = 0.001


# ===================== CREATE CUSTOMER BOTTLES =====================

def create_customer_bottle_vouchers(customers):
    print("=" * 70)
    print("CREATING CUSTOMER BOTTLE VOUCHERS")
    print("=" * 70)

    customer_vouchers = {}
    total_bottles = 0

    for customer_id, customer_data in customers.items():
        customer_vouchers[customer_id] = {}

        product_a_bottles = int(customer_data['product_a_qty'])
        if product_a_bottles > 0:
            customer_vouchers[customer_id]['product_a'] = {}

            for bottle_num in range(1, product_a_bottles + 1):
                voucher_name = f"cust_bottle_{customer_id}_A_{bottle_num}"
                customer_vouchers[customer_id]['product_a'][voucher_name] = 0

            total_bottles += product_a_bottles

        product_b_bottles = int(customer_data['product_b_qty'])
        if product_b_bottles > 0:
            customer_vouchers[customer_id]['product_b'] = {}

            for bottle_num in range(1, product_b_bottles + 1):
                voucher_name = f"cust_bottle_{customer_id}_B_{bottle_num}"
                customer_vouchers[customer_id]['product_b'][voucher_name] = 0

            total_bottles += product_b_bottles

    print(f"\nCreated {total_bottles} customer bottle vouchers")
    return customer_vouchers, total_bottles


# ===================== CREATE RETAILER BOTTLES =====================

def create_retailer_bottle_vouchers(retailers):
    print("\n" + "=" * 70)
    print("CREATING RETAILER BOTTLE VOUCHERS")
    print("=" * 70)

    retailer_vouchers = {}
    total_bottles = 0

    for retailer_id, retailer_data in retailers.items():
        retailer_vouchers[retailer_id] = {}

        product_a_bottles = int(retailer_data['product_a_qty'])
        if product_a_bottles > 0:
            retailer_vouchers[retailer_id]['product_a'] = {}

            for bottle_num in range(1, product_a_bottles + 1):
                voucher_name = f"ret_bottle_{retailer_id}_A_{bottle_num}"
                retailer_vouchers[retailer_id]['product_a'][voucher_name] = 0

            total_bottles += product_a_bottles

        product_b_bottles = int(retailer_data['product_b_qty'])
        if product_b_bottles > 0:
            retailer_vouchers[retailer_id]['product_b'] = {}

            for bottle_num in range(1, product_b_bottles + 1):
                voucher_name = f"ret_bottle_{retailer_id}_B_{bottle_num}"
                retailer_vouchers[retailer_id]['product_b'][voucher_name] = 0

            total_bottles += product_b_bottles

    print(f"\nCreated {total_bottles} retailer bottle vouchers")
    return retailer_vouchers, total_bottles

# ===================== CREATE VOUCHERS FOR DISTRIBUTORS (BOTTLES) =====================

def create_distributor_bottle_vouchers(distributors):
    """
    Create a voucher variable for EACH BOTTLE bought by distributors.
    All initialized to 0.
    """

    print("\n" + "=" * 70)
    print("CREATING DISTRIBUTOR BOTTLE VOUCHERS")
    print("=" * 70)

    distributor_vouchers = {}
    total_bottles = 0

    for distributor_id, distributor_data in distributors.items():

        distributor_vouchers[distributor_id] = {}

        # Product A
        product_a_bottles = int(
            distributor_data['product_a_qty']
        )

        if product_a_bottles > 0:

            distributor_vouchers[
                distributor_id
            ]['product_a'] = {}

            for bottle_num in range(
                1,
                product_a_bottles + 1
            ):

                voucher_name = (
                    f"dist_bottle_{distributor_id}_A_{bottle_num}"
                )

                distributor_vouchers[
                    distributor_id
                ]['product_a'][voucher_name] = 0

            total_bottles += product_a_bottles

        # Product B
        product_b_bottles = int(
            distributor_data['product_b_qty']
        )

        if product_b_bottles > 0:

            distributor_vouchers[
                distributor_id
            ]['product_b'] = {}

            for bottle_num in range(
                1,
                product_b_bottles + 1
            ):

                voucher_name = (
                    f"dist_bottle_{distributor_id}_B_{bottle_num}"
                )

                distributor_vouchers[
                    distributor_id
                ]['product_b'][voucher_name] = 0

            total_bottles += product_b_bottles

    print(
        f"\n✓ Created {total_bottles} distributor bottle vouchers"
    )

    return distributor_vouchers, total_bottles

# ===================== CREATE RETAILER CARTONS =====================

def create_retailer_carton_vouchers(retailers, carton_size=CARTON_SIZE):
    print("\n" + "=" * 70)
    print("CREATING RETAILER CARTON VOUCHERS")
    print("=" * 70)

    retailer_carton_vouchers = {}
    total_cartons = 0

    for retailer_id, retailer_data in retailers.items():
        retailer_carton_vouchers[retailer_id] = {}

        for product_key, label, product_name in (
            ('product_a_qty', 'A', 'product_a'),
            ('product_b_qty', 'B', 'product_b')
        ):
            bottle_qty = int(retailer_data[product_key])

            if bottle_qty > 0:
                carton_count = math.ceil(bottle_qty / carton_size)
                retailer_carton_vouchers[retailer_id][product_name] = {}

                for carton_num in range(1, carton_count + 1):
                    voucher_name = (
                        f"ret_carton_{retailer_id}_{label}_{carton_num}"
                    )
                    retailer_carton_vouchers[
                        retailer_id
                    ][product_name][voucher_name] = 0

                total_cartons += carton_count

    print(
        f"\nCreated {total_cartons} retailer carton vouchers "
        f"({carton_size} bottles/carton)"
    )
    return retailer_carton_vouchers, total_cartons


# ===================== CREATE DISTRIBUTOR CARTON VOUCHERS =====================

def create_distributor_carton_vouchers(
    distributors,
    carton_size=CARTON_SIZE
):
    """
    Create distributor carton vouchers.

    Product A:
        1 voucher for every 3 cartons.

    Product B:
        1 voucher for every 4 cartons.

    All voucher values are initialized to 0.
    """

    print("\n" + "=" * 70)
    print("CREATING DISTRIBUTOR CARTON VOUCHERS")
    print("=" * 70)

    distributor_carton_vouchers = {}
    total_vouchers = 0

    for distributor_id, distributor_data in distributors.items():

        distributor_carton_vouchers[distributor_id] = {}

        # ============================================================
        # PRODUCT A
        # 1 VOUCHER FOR EVERY 3 CARTONS
        # ============================================================

        product_a_bottles = int(
            distributor_data['product_a_qty']
        )

        if product_a_bottles > 0:

            carton_count = math.ceil(
                product_a_bottles / carton_size
            )

            voucher_count = math.ceil(
                carton_count / 3
            )

            distributor_carton_vouchers[
                distributor_id
            ]['product_a'] = {}

            for voucher_num in range(
                1,
                voucher_count + 1
            ):

                voucher_name = (
                    f"dist_carton_"
                    f"{distributor_id}_A_{voucher_num}"
                )

                distributor_carton_vouchers[
                    distributor_id
                ]['product_a'][voucher_name] = 0

            total_vouchers += voucher_count

        # ============================================================
        # PRODUCT B
        # 1 VOUCHER FOR EVERY 4 CARTONS
        # ============================================================

        product_b_bottles = int(
            distributor_data['product_b_qty']
        )

        if product_b_bottles > 0:

            carton_count = math.ceil(
                product_b_bottles / carton_size
            )

            voucher_count = math.ceil(
                carton_count / 4
            )

            distributor_carton_vouchers[
                distributor_id
            ]['product_b'] = {}

            for voucher_num in range(
                1,
                voucher_count + 1
            ):

                voucher_name = (
                    f"dist_carton_"
                    f"{distributor_id}_B_{voucher_num}"
                )

                distributor_carton_vouchers[
                    distributor_id
                ]['product_b'][voucher_name] = 0

            total_vouchers += voucher_count

    print(
        f"\n✓ Created {total_vouchers} "
        f"distributor carton vouchers"
    )

    return distributor_carton_vouchers, total_vouchers

# ===================== FLATTEN FOR LP =====================

def flatten_all_vouchers(
    customer_vouchers,
    retailer_vouchers,
    distributor_vouchers,
    retailer_carton_vouchers,
    distributor_carton_vouchers
):
    print("\n" + "=" * 70)
    print("CREATING INTEGER LP VARIABLES")
    print("=" * 70)

    # ------------------------------------------------------------
    # Helper function
    # ------------------------------------------------------------

    def check_within(label, lo, hi, parent_lo, parent_hi):

        if lo < parent_lo or hi > parent_hi:
            raise ValueError(
                f"{label} [{lo}, {hi}] is outside "
                f"parent range [{parent_lo}, {parent_hi}]"
            )

    # ------------------------------------------------------------
    # Check all individual bounds
    # ------------------------------------------------------------

    check_within(
        "Customer Bottle A",
        Customer_BOTTLE_A_LOW,
        Customer_BOTTLE_A_HIGH,
        BOTTLE_LOW,
        BOTTLE_HIGH
    )

    check_within(
        "Customer Bottle B",
        Customer_BOTTLE_B_LOW,
        Customer_BOTTLE_B_HIGH,
        BOTTLE_LOW,
        BOTTLE_HIGH
    )

    check_within(
        "Retailer Bottle A",
        RETAILER_BOTTLE_A_LOW,
        RETAILER_BOTTLE_A_HIGH,
        BOTTLE_LOW,
        BOTTLE_HIGH
    )

    check_within(
        "Retailer Bottle B",
        RETAILER_BOTTLE_B_LOW,
        RETAILER_BOTTLE_B_HIGH,
        BOTTLE_LOW,
        BOTTLE_HIGH
    )

    check_within(
        "Distributor Bottle A",
        DISTRIBUTOR_BOTTLE_A_LOW,
        DISTRIBUTOR_BOTTLE_A_HIGH,
        BOTTLE_LOW,
        BOTTLE_HIGH
    )

    check_within(
        "Distributor Bottle B",
        DISTRIBUTOR_BOTTLE_B_LOW,
        DISTRIBUTOR_BOTTLE_B_HIGH,
        BOTTLE_LOW,
        BOTTLE_HIGH
    )

    check_within(
        "Retailer Carton A",
        RETAILER_CARTON_A_LOW,
        RETAILER_CARTON_A_HIGH,
        CARTON_LOW,
        CARTON_HIGH
    )

    check_within(
        "Retailer Carton B",
        RETAILER_CARTON_B_LOW,
        RETAILER_CARTON_B_HIGH,
        CARTON_LOW,
        CARTON_HIGH
    )

    check_within(
        "Distributor Carton A",
        DISTRIBUTOR_CARTON_A_LOW,
        DISTRIBUTOR_CARTON_A_HIGH,
        CARTON_LOW,
        CARTON_HIGH
    )

    check_within(
        "Distributor Carton B",
        DISTRIBUTOR_CARTON_B_LOW,
        DISTRIBUTOR_CARTON_B_HIGH,
        CARTON_LOW,
        CARTON_HIGH
    )

    # ------------------------------------------------------------
    # Storage for all LP variables
    # ------------------------------------------------------------

    all_lp_vouchers = {}

    # ============================================================
    # CUSTOMER BOTTLES
    # ============================================================

    for customer_id, products in customer_vouchers.items():

        for product, vouchers in products.items():

            if product == "product_a":
                lo = Customer_BOTTLE_A_LOW
                hi = Customer_BOTTLE_A_HIGH

            elif product == "product_b":
                lo = Customer_BOTTLE_B_LOW
                hi = Customer_BOTTLE_B_HIGH

            else:
                continue

            for voucher_name in vouchers.keys():

                all_lp_vouchers[voucher_name] = LpVariable(
                    voucher_name,
                    lowBound=lo,
                    upBound=hi,
                    cat=LpInteger
                )

    # ============================================================
    # RETAILER BOTTLES
    # ============================================================

    for retailer_id, products in retailer_vouchers.items():

        for product, vouchers in products.items():

            if product == "product_a":
                lo = RETAILER_BOTTLE_A_LOW
                hi = RETAILER_BOTTLE_A_HIGH

            elif product == "product_b":
                lo = RETAILER_BOTTLE_B_LOW
                hi = RETAILER_BOTTLE_B_HIGH

            else:
                continue

            for voucher_name in vouchers.keys():

                all_lp_vouchers[voucher_name] = LpVariable(
                    voucher_name,
                    lowBound=lo,
                    upBound=hi,
                    cat=LpInteger
                )

    # ============================================================
    # DISTRIBUTOR BOTTLES
    # ============================================================

    for distributor_id, products in distributor_vouchers.items():

        for product, vouchers in products.items():

            if product == "product_a":
                lo = DISTRIBUTOR_BOTTLE_A_LOW
                hi = DISTRIBUTOR_BOTTLE_A_HIGH

            elif product == "product_b":
                lo = DISTRIBUTOR_BOTTLE_B_LOW
                hi = DISTRIBUTOR_BOTTLE_B_HIGH

            else:
                continue

            for voucher_name in vouchers.keys():

                all_lp_vouchers[voucher_name] = LpVariable(
                    voucher_name,
                    lowBound=lo,
                    upBound=hi,
                    cat=LpInteger
                )

    # ============================================================
    # RETAILER CARTONS
    # ============================================================

    for retailer_id, products in retailer_carton_vouchers.items():

        for product, vouchers in products.items():

            if product == "product_a":
                lo = RETAILER_CARTON_A_LOW
                hi = RETAILER_CARTON_A_HIGH

            elif product == "product_b":
                lo = RETAILER_CARTON_B_LOW
                hi = RETAILER_CARTON_B_HIGH

            else:
                continue

            for voucher_name in vouchers.keys():

                all_lp_vouchers[voucher_name] = LpVariable(
                    voucher_name,
                    lowBound=lo,
                    upBound=hi,
                    cat=LpInteger
                )

    # ============================================================
    # DISTRIBUTOR CARTONS
    # ============================================================

    for distributor_id, products in distributor_carton_vouchers.items():

        for product, vouchers in products.items():

            if product == "product_a":
                lo = DISTRIBUTOR_CARTON_A_LOW
                hi = DISTRIBUTOR_CARTON_A_HIGH

            elif product == "product_b":
                lo = DISTRIBUTOR_CARTON_B_LOW
                hi = DISTRIBUTOR_CARTON_B_HIGH

            else:
                continue

            for voucher_name in vouchers.keys():

                all_lp_vouchers[voucher_name] = LpVariable(
                    voucher_name,
                    lowBound=lo,
                    upBound=hi,
                    cat=LpInteger
                )

    # ============================================================
    # OUTPUT
    # ============================================================

    print(
        f"\nCreated {len(all_lp_vouchers)} "
        f"INTEGER voucher variables"
    )

    print(
        f"  Customer bottles:    {sum(len(p) for p in customer_vouchers.values())}"
    )

    print(
        f"  Retailer bottles:    {sum(len(p) for p in retailer_vouchers.values())}"
    )

    print(
        f"  Distributor bottles: {sum(len(p) for p in distributor_vouchers.values())}"
    )

    print(
        f"  Retailer cartons:    {sum(len(p) for p in retailer_carton_vouchers.values())}"
    )

    print(
        f"  Distributor cartons: {sum(len(p) for p in distributor_carton_vouchers.values())}"
    )

    print("\nVoucher bounds being used:")

    print(
        f"  Customer Bottle A: "
        f"{Customer_BOTTLE_A_LOW} - {Customer_BOTTLE_A_HIGH}"
    )

    print(
        f"  Customer Bottle B: "
        f"{Customer_BOTTLE_B_LOW} - {Customer_BOTTLE_B_HIGH}"
    )

    print(
        f"  Retailer Bottle A: "
        f"{RETAILER_BOTTLE_A_LOW} - {RETAILER_BOTTLE_A_HIGH}"
    )

    print(
        f"  Retailer Bottle B: "
        f"{RETAILER_BOTTLE_B_LOW} - {RETAILER_BOTTLE_B_HIGH}"
    )

    print(
        f"  Distributor Bottle A: "
        f"{DISTRIBUTOR_BOTTLE_A_LOW} - {DISTRIBUTOR_BOTTLE_A_HIGH}"
    )

    print(
        f"  Distributor Bottle B: "
        f"{DISTRIBUTOR_BOTTLE_B_LOW} - {DISTRIBUTOR_BOTTLE_B_HIGH}"
    )

    print(
        f"  Retailer Carton A: "
        f"{RETAILER_CARTON_A_LOW} - {RETAILER_CARTON_A_HIGH}"
    )

    print(
        f"  Retailer Carton B: "
        f"{RETAILER_CARTON_B_LOW} - {RETAILER_CARTON_B_HIGH}"
    )

    print(
        f"  Distributor Carton A: "
        f"{DISTRIBUTOR_CARTON_A_LOW} - {DISTRIBUTOR_CARTON_A_HIGH}"
    )

    print(
        f"  Distributor Carton B: "
        f"{DISTRIBUTOR_CARTON_B_LOW} - {DISTRIBUTOR_CARTON_B_HIGH}"
    )

    return all_lp_vouchers

# ===================== BUILD LP =====================

def build_problem_with_sum_constraints(all_lp_vouchers):
    print("\n" + "=" * 70)
    print("BUILDING MAXIMIZATION LP + SUM CONSTRAINTS")
    print("=" * 70)

    prob = LpProblem("Voucher_Allocation", LpMaximize)

    # ============================================================
    # CLASSIFY VOUCHER VARIABLES
    # ============================================================

    customer_bottle_a = []
    customer_bottle_b = []

    retailer_bottle_a = []
    retailer_bottle_b = []

    distributor_bottle_a = []
    distributor_bottle_b = []

    retailer_carton_a = []
    retailer_carton_b = []

    distributor_carton_a = []
    distributor_carton_b = []

    for name, var in all_lp_vouchers.items():

        # --------------------------------------------------------
        # CUSTOMER BOTTLES
        # --------------------------------------------------------

        if name.startswith("cust_bottle_"):

            if "_A_" in name:
                customer_bottle_a.append(var)

            elif "_B_" in name:
                customer_bottle_b.append(var)

        # --------------------------------------------------------
        # RETAILER BOTTLES
        # --------------------------------------------------------

        elif name.startswith("ret_bottle_"):

            if "_A_" in name:
                retailer_bottle_a.append(var)

            elif "_B_" in name:
                retailer_bottle_b.append(var)

        # --------------------------------------------------------
        # DISTRIBUTOR BOTTLES
        # --------------------------------------------------------

        elif name.startswith("dist_bottle_"):

            if "_A_" in name:
                distributor_bottle_a.append(var)

            elif "_B_" in name:
                distributor_bottle_b.append(var)

        # --------------------------------------------------------
        # RETAILER CARTONS
        # --------------------------------------------------------

        elif name.startswith("ret_carton_"):

            if "_A_" in name:
                retailer_carton_a.append(var)

            elif "_B_" in name:
                retailer_carton_b.append(var)

        # --------------------------------------------------------
        # DISTRIBUTOR CARTONS
        # --------------------------------------------------------

        elif name.startswith("dist_carton_"):

            if "_A_" in name:
                distributor_carton_a.append(var)

            elif "_B_" in name:
                distributor_carton_b.append(var)

    # ============================================================
    # COMBINE BOTTLE VARIABLES
    # ============================================================

    bottle_vars = (
        customer_bottle_a
        + customer_bottle_b
        + retailer_bottle_a
        + retailer_bottle_b
        + distributor_bottle_a
        + distributor_bottle_b
    )

    # ============================================================
    # COMBINE CARTON VARIABLES
    # ============================================================

    carton_vars = (
        retailer_carton_a
        + retailer_carton_b
        + distributor_carton_a
        + distributor_carton_b
    )

    # ============================================================
    # PRINT COUNTS
    # ============================================================

    print("\nVoucher counts:")

    print(
        f"  Customer Bottle A:     "
        f"{len(customer_bottle_a)}"
    )

    print(
        f"  Customer Bottle B:     "
        f"{len(customer_bottle_b)}"
    )

    print(
        f"  Retailer Bottle A:     "
        f"{len(retailer_bottle_a)}"
    )

    print(
        f"  Retailer Bottle B:     "
        f"{len(retailer_bottle_b)}"
    )

    print(
        f"  Distributor Bottle A:  "
        f"{len(distributor_bottle_a)}"
    )

    print(
        f"  Distributor Bottle B:  "
        f"{len(distributor_bottle_b)}"
    )

    print(
        f"  Retailer Carton A:     "
        f"{len(retailer_carton_a)}"
    )

    print(
        f"  Retailer Carton B:     "
        f"{len(retailer_carton_b)}"
    )

    print(
        f"  Distributor Carton A:  "
        f"{len(distributor_carton_a)}"
    )

    print(
        f"  Distributor Carton B:  "
        f"{len(distributor_carton_b)}"
    )

    print("\nCombined counts:")

    print(
        f"  Bottle vouchers: "
        f"{len(bottle_vars)}"
    )

    print(
        f"  Carton vouchers: "
        f"{len(carton_vars)}"
    )

    # ============================================================
    # OVERALL BOTTLE SUM CONSTRAINTS
    # ============================================================

    prob += (
        lpSum(bottle_vars) >= BOTTLE_SUM_MIN
    ), "Bottle_Sum_Min"

    prob += (
        lpSum(bottle_vars) <= BOTTLE_SUM_MAX
    ), "Bottle_Sum_Max"

    # ============================================================
    # OVERALL CARTON SUM CONSTRAINTS
    # ============================================================

    prob += (
        lpSum(carton_vars) >= CARTON_SUM_MIN
    ), "Carton_Sum_Min"

    prob += (
        lpSum(carton_vars) <= CARTON_SUM_MAX
    ), "Carton_Sum_Max"

    # ============================================================
    # CUSTOMER BOTTLE A SUM
    # ============================================================

    prob += (
        lpSum(customer_bottle_a)
        >= SumCustomer_BOTTLE_A_LOW
    ), "Customer_Bottle_A_Sum_Min"

    prob += (
        lpSum(customer_bottle_a)
        <= SumCustomer_BOTTLE_A_HIGH
    ), "Customer_Bottle_A_Sum_Max"

    # ============================================================
    # CUSTOMER BOTTLE B SUM
    # ============================================================

    prob += (
        lpSum(customer_bottle_b)
        >= SumCustomer_BOTTLE_B_LOW
    ), "Customer_Bottle_B_Sum_Min"

    prob += (
        lpSum(customer_bottle_b)
        <= SumCustomer_BOTTLE_B_HIGH
    ), "Customer_Bottle_B_Sum_Max"

    # ============================================================
    # RETAILER BOTTLE A SUM
    # ============================================================

    prob += (
        lpSum(retailer_bottle_a)
        >= SumRETAILER_BOTTLE_A_LOW
    ), "Retailer_Bottle_A_Sum_Min"

    prob += (
        lpSum(retailer_bottle_a)
        <= SumRETAILER_BOTTLE_A_HIGH
    ), "Retailer_Bottle_A_Sum_Max"

    # ============================================================
    # RETAILER BOTTLE B SUM
    # ============================================================

    prob += (
        lpSum(retailer_bottle_b)
        >= SumRETAILER_BOTTLE_B_LOW
    ), "Retailer_Bottle_B_Sum_Min"

    prob += (
        lpSum(retailer_bottle_b)
        <= SumRETAILER_BOTTLE_B_HIGH
    ), "Retailer_Bottle_B_Sum_Max"

    # ============================================================
    # DISTRIBUTOR BOTTLE A SUM
    # ============================================================

    prob += (
        lpSum(distributor_bottle_a)
        >= SumDISTRIBUTOR_BOTTLE_A_LOW
    ), "Distributor_Bottle_A_Sum_Min"

    prob += (
        lpSum(distributor_bottle_a)
        <= SumDISTRIBUTOR_BOTTLE_A_HIGH
    ), "Distributor_Bottle_A_Sum_Max"

    # ============================================================
    # DISTRIBUTOR BOTTLE B SUM
    # ============================================================

    prob += (
        lpSum(distributor_bottle_b)
        >= SumDISTRIBUTOR_BOTTLE_B_LOW
    ), "Distributor_Bottle_B_Sum_Min"

    prob += (
        lpSum(distributor_bottle_b)
        <= SumDISTRIBUTOR_BOTTLE_B_HIGH
    ), "Distributor_Bottle_B_Sum_Max"

    # ============================================================
    # RETAILER CARTON A SUM
    # ============================================================

    prob += (
        lpSum(retailer_carton_a)
        >= SumRETAILER_CARTON_A_LOW
    ), "Retailer_Carton_A_Sum_Min"

    prob += (
        lpSum(retailer_carton_a)
        <= SumRETAILER_CARTON_A_HIGH
    ), "Retailer_Carton_A_Sum_Max"

    # ============================================================
    # RETAILER CARTON B SUM
    # ============================================================

    prob += (
        lpSum(retailer_carton_b)
        >= SumRETAILER_CARTON_B_LOW
    ), "Retailer_Carton_B_Sum_Min"

    prob += (
        lpSum(retailer_carton_b)
        <= SumRETAILER_CARTON_B_HIGH
    ), "Retailer_Carton_B_Sum_Max"

    # ============================================================
    # DISTRIBUTOR CARTON A SUM
    # ============================================================

    prob += (
        lpSum(distributor_carton_a)
        >= SumDISTRIBUTOR_CARTON_A_LOW
    ), "Distributor_Carton_A_Sum_Min"

    prob += (
        lpSum(distributor_carton_a)
        <= SumDISTRIBUTOR_CARTON_A_HIGH
    ), "Distributor_Carton_A_Sum_Max"

    # ============================================================
    # DISTRIBUTOR CARTON B SUM
    # ============================================================

    prob += (
        lpSum(distributor_carton_b)
        >= SumDISTRIBUTOR_CARTON_B_LOW
    ), "Distributor_Carton_B_Sum_Min"

    prob += (
        lpSum(distributor_carton_b)
        <= SumDISTRIBUTOR_CARTON_B_HIGH
    ), "Distributor_Carton_B_Sum_Max"

    # ============================================================
    # TOTAL SUM CONSTRAINTS
    # ============================================================

    prob += (
        lpSum(bottle_vars)
        + lpSum(carton_vars)
        >= TOTAL_SUM_MIN
    ), "Total_Sum_Min"

    prob += (
        lpSum(bottle_vars)
        + lpSum(carton_vars)
        <= TOTAL_SUM_MAX
    ), "Total_Sum_Max"

    # ============================================================
    # PRINT CONSTRAINT SUMMARY
    # ============================================================

    print("\nAdded constraints:")

    print("  2 overall bottle sum constraints")
    print("  2 overall carton sum constraints")
    print("  20 category/product sum constraints")
    print("  2 total sum constraints")

    print("\nTotal sum constraints added: 26")

    return prob, bottle_vars, carton_vars

# ===================== DIVERSITY OBJECTIVE =====================

def add_diversity_objective(
    prob,
    all_lp_vouchers,
    lambda_weight=LAMBDA_WEIGHT
):
    """
    PRIMARY:
        Maximize the number of distinct voucher values USED
        separately for each entity/product category.

    SECONDARY:
        Maximize pairwise distance between the values used
        inside each category.

    Categories:
        1. Customer Bottle A
        2. Customer Bottle B
        3. Retailer Bottle A
        4. Retailer Bottle B
        5. Distributor Bottle A
        6. Distributor Bottle B
        7. Retailer Carton A
        8. Retailer Carton B
        9. Distributor Carton A
        10. Distributor Carton B
    """

    print("\n" + "=" * 70)
    print("ADDING DIVERSITY OBJECTIVE")
    print("=" * 70)

    groups = {
        "customer_bottle_A": {
            "prefix": "cust_bottle_",
            "product": "_A_",
            "low": Customer_BOTTLE_A_LOW,
            "high": Customer_BOTTLE_A_HIGH,
        },
        "customer_bottle_B": {
            "prefix": "cust_bottle_",
            "product": "_B_",
            "low": Customer_BOTTLE_B_LOW,
            "high": Customer_BOTTLE_B_HIGH,
        },
        "retailer_bottle_A": {
            "prefix": "ret_bottle_",
            "product": "_A_",
            "low": RETAILER_BOTTLE_A_LOW,
            "high": RETAILER_BOTTLE_A_HIGH,
        },
        "retailer_bottle_B": {
            "prefix": "ret_bottle_",
            "product": "_B_",
            "low": RETAILER_BOTTLE_B_LOW,
            "high": RETAILER_BOTTLE_B_HIGH,
        },
        "distributor_bottle_A": {
            "prefix": "dist_bottle_",
            "product": "_A_",
            "low": DISTRIBUTOR_BOTTLE_A_LOW,
            "high": DISTRIBUTOR_BOTTLE_A_HIGH,
        },
        "distributor_bottle_B": {
            "prefix": "dist_bottle_",
            "product": "_B_",
            "low": DISTRIBUTOR_BOTTLE_B_LOW,
            "high": DISTRIBUTOR_BOTTLE_B_HIGH,
        },
        "retailer_carton_A": {
            "prefix": "ret_carton_",
            "product": "_A_",
            "low": RETAILER_CARTON_A_LOW,
            "high": RETAILER_CARTON_A_HIGH,
        },
        "retailer_carton_B": {
            "prefix": "ret_carton_",
            "product": "_B_",
            "low": RETAILER_CARTON_B_LOW,
            "high": RETAILER_CARTON_B_HIGH,
        },
        "distributor_carton_A": {
            "prefix": "dist_carton_",
            "product": "_A_",
            "low": DISTRIBUTOR_CARTON_A_LOW,
            "high": DISTRIBUTOR_CARTON_A_HIGH,
        },
        "distributor_carton_B": {
            "prefix": "dist_carton_",
            "product": "_B_",
            "low": DISTRIBUTOR_CARTON_B_LOW,
            "high": DISTRIBUTOR_CARTON_B_HIGH,
        },
    }

    distinct_terms = []
    pairwise_distance_terms = []

    for group_name, group_data in groups.items():

        vars_list = [
            var
            for name, var in all_lp_vouchers.items()
            if name.startswith(group_data["prefix"])
            and group_data["product"] in name
        ]

        possible_values = list(
            range(
                group_data["low"],
                group_data["high"] + 1
            )
        )

        if not vars_list:
            print(f"\n{group_name}: 0 vouchers")
            continue

        print(f"\n{group_name}:")
        print(f"  vouchers = {len(vars_list)}")
        print(f"  possible values = {possible_values}")

        # ------------------------------------------------------------
        # USED VALUE VARIABLES
        # used[v] = 1 iff at least one voucher uses value v
        # ------------------------------------------------------------

        used = {
            value: LpVariable(
                f"{group_name}_used_{value}",
                cat=LpBinary
            )
            for value in possible_values
        }

        for value in possible_values:
            distinct_terms.append(used[value])

        # ------------------------------------------------------------
        # ASSIGNMENT VARIABLES
        # assign[i,v] = 1 iff voucher i receives value v
        # ------------------------------------------------------------

        assignment = {}

        for i, voucher in enumerate(vars_list):

            assignment[i] = {}

            for value in possible_values:

                assignment[i][value] = LpVariable(
                    f"{group_name}_assign_{i}_{value}",
                    cat=LpBinary
                )

                # Assignment implies that the value is used.
                prob += (
                    assignment[i][value]
                    <= used[value]
                ), (
                    f"{group_name}_assign_used_{i}_{value}"
                )

            # Exactly one value per voucher.
            prob += (
                lpSum(
                    assignment[i][value]
                    for value in possible_values
                ) == 1
            ), f"{group_name}_one_value_{i}"

            # Link assignment variables to actual voucher value.
            prob += (
                voucher
                ==
                lpSum(
                    value * assignment[i][value]
                    for value in possible_values
                )
            ), f"{group_name}_value_link_{i}"

        # ------------------------------------------------------------
        # USED VALUE LINKING
        # ------------------------------------------------------------

        for value in possible_values:

            number_using_value = lpSum(
                assignment[i][value]
                for i in range(len(vars_list))
            )

            prob += (
                number_using_value >= used[value]
            ), (
                f"{group_name}_used_lower_{value}"
            )

            prob += (
                number_using_value
                <= len(vars_list) * used[value]
            ), (
                f"{group_name}_used_upper_{value}"
            )

        # ------------------------------------------------------------
        # PAIRWISE DISTANCE
        # ------------------------------------------------------------

        for i in range(len(possible_values)):

            for j in range(i + 1, len(possible_values)):

                value_i = possible_values[i]
                value_j = possible_values[j]

                pair_used = LpVariable(
                    f"{group_name}_pair_{value_i}_{value_j}",
                    cat=LpBinary
                )

                prob += (
                    pair_used <= used[value_i]
                ), (
                    f"{group_name}_pair_i_{value_i}_{value_j}"
                )

                prob += (
                    pair_used <= used[value_j]
                ), (
                    f"{group_name}_pair_j_{value_i}_{value_j}"
                )

                prob += (
                    pair_used
                    >= used[value_i] + used[value_j] - 1
                ), (
                    f"{group_name}_pair_both_{value_i}_{value_j}"
                )

                pairwise_distance_terms.append(
                    abs(value_j - value_i) * pair_used
                )

    # ------------------------------------------------------------
    # FINAL OBJECTIVE
    # ------------------------------------------------------------

    distinct_part = lpSum(distinct_terms)
    distance_part = lpSum(pairwise_distance_terms)

    prob += (
        distinct_part
        + lambda_weight * distance_part
    ), "Maximize_Voucher_Diversity"

    print("\nDiversity objective:")
    print("  PRIMARY   = maximize distinct values")
    print("  SECONDARY = maximize pairwise distance")
    print(f"  Lambda    = {lambda_weight}")

    print("\nDiversity is separated by:")
    print("  Customer   + Bottle + Product")
    print("  Retailer   + Bottle + Product")
    print("  Distributor+ Bottle + Product")
    print("  Retailer   + Carton + Product")
    print("  Distributor+ Carton + Product")

    return prob


# ===================== SANITY CHECK =====================

def sanity_check_feasibility(bottle_vars, carton_vars):

    print("\n" + "=" * 70)
    print("FEASIBILITY SANITY CHECK")
    print("=" * 70)

    groups = {
        "Customer Bottle A": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("cust_bottle_") and "_A_" in n
        ],
        "Customer Bottle B": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("cust_bottle_") and "_B_" in n
        ],
        "Retailer Bottle A": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("ret_bottle_") and "_A_" in n
        ],
        "Retailer Bottle B": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("ret_bottle_") and "_B_" in n
        ],
        "Distributor Bottle A": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("dist_bottle_") and "_A_" in n
        ],
        "Distributor Bottle B": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("dist_bottle_") and "_B_" in n
        ],
        "Retailer Carton A": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("ret_carton_") and "_A_" in n
        ],
        "Retailer Carton B": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("ret_carton_") and "_B_" in n
        ],
        "Distributor Carton A": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("dist_carton_") and "_A_" in n
        ],
        "Distributor Carton B": [
            v for n, v in all_lp_vouchers.items()
            if n.startswith("dist_carton_") and "_B_" in n
        ],
    }

    bounds = {
        "Customer Bottle A": (
            Customer_BOTTLE_A_LOW,
            Customer_BOTTLE_A_HIGH,
        ),
        "Customer Bottle B": (
            Customer_BOTTLE_B_LOW,
            Customer_BOTTLE_B_HIGH,
        ),
        "Retailer Bottle A": (
            RETAILER_BOTTLE_A_LOW,
            RETAILER_BOTTLE_A_HIGH,
        ),
        "Retailer Bottle B": (
            RETAILER_BOTTLE_B_LOW,
            RETAILER_BOTTLE_B_HIGH,
        ),
        "Distributor Bottle A": (
            DISTRIBUTOR_BOTTLE_A_LOW,
            DISTRIBUTOR_BOTTLE_A_HIGH,
        ),
        "Distributor Bottle B": (
            DISTRIBUTOR_BOTTLE_B_LOW,
            DISTRIBUTOR_BOTTLE_B_HIGH,
        ),
        "Retailer Carton A": (
            RETAILER_CARTON_A_LOW,
            RETAILER_CARTON_A_HIGH,
        ),
        "Retailer Carton B": (
            RETAILER_CARTON_B_LOW,
            RETAILER_CARTON_B_HIGH,
        ),
        "Distributor Carton A": (
            DISTRIBUTOR_CARTON_A_LOW,
            DISTRIBUTOR_CARTON_A_HIGH,
        ),
        "Distributor Carton B": (
            DISTRIBUTOR_CARTON_B_LOW,
            DISTRIBUTOR_CARTON_B_HIGH,
        ),
    }

    print("\nCATEGORY FEASIBILITY")

    category_min_total = 0
    category_max_total = 0

    for group_name, vars_list in groups.items():

        lo, hi = bounds[group_name]

        count = len(vars_list)
        minimum = count * lo
        maximum = count * hi

        category_min_total += minimum
        category_max_total += maximum

        print("\n" + group_name)
        print("-" * 50)
        print(f"  Voucher count: {count}")
        print(f"  Voucher bounds: [{lo}, {hi}]")
        print(f"  Achievable sum: [{minimum}, {maximum}]")

    print("\n" + "=" * 70)
    print("OVERALL BOTTLE FEASIBILITY")
    print("=" * 70)

    bottle_min_possible = sum(
        len(groups[name]) * bounds[name][0]
        for name in groups
        if "Bottle" in name
    )

    bottle_max_possible = sum(
        len(groups[name]) * bounds[name][1]
        for name in groups
        if "Bottle" in name
    )

    print(
        f"Achievable bottle range: "
        f"[{bottle_min_possible}, {bottle_max_possible}]"
    )

    print(
        f"Required bottle range: "
        f"[{BOTTLE_SUM_MIN}, {BOTTLE_SUM_MAX}]"
    )

    if (
        bottle_max_possible < BOTTLE_SUM_MIN
        or bottle_min_possible > BOTTLE_SUM_MAX
    ):
        print("WARNING: overall bottle range is infeasible.")
    else:
        print("Bottle range is feasible.")

    print("\n" + "=" * 70)
    print("OVERALL CARTON FEASIBILITY")
    print("=" * 70)

    carton_min_possible = sum(
        len(groups[name]) * bounds[name][0]
        for name in groups
        if "Carton" in name
    )

    carton_max_possible = sum(
        len(groups[name]) * bounds[name][1]
        for name in groups
        if "Carton" in name
    )

    print(
        f"Achievable carton range: "
        f"[{carton_min_possible}, {carton_max_possible}]"
    )

    print(
        f"Required carton range: "
        f"[{CARTON_SUM_MIN}, {CARTON_SUM_MAX}]"
    )

    if (
        carton_max_possible < CARTON_SUM_MIN
        or carton_min_possible > CARTON_SUM_MAX
    ):
        print("WARNING: overall carton range is infeasible.")
    else:
        print("Carton range is feasible.")

    print("\n" + "=" * 70)
    print("OVERALL TOTAL FEASIBILITY")
    print("=" * 70)

    total_min_possible = (
        bottle_min_possible
        + carton_min_possible
    )

    total_max_possible = (
        bottle_max_possible
        + carton_max_possible
    )

    print(
        f"Achievable total range: "
        f"[{total_min_possible}, {total_max_possible}]"
    )

    print(
        f"Required total range: "
        f"[{TOTAL_SUM_MIN}, {TOTAL_SUM_MAX}]"
    )

    if (
        total_max_possible < TOTAL_SUM_MIN
        or total_min_possible > TOTAL_SUM_MAX
    ):
        print("WARNING: overall total range is infeasible.")
    else:
        print("Total range is feasible.")


# ===================== PRINT EXACT COUNTS =====================

def print_value_counts(all_lp_vouchers):
    """
    Prints the exact number of vouchers assigned to every
    possible value for:

      - Bottle Product A
      - Bottle Product B
      - Carton Product A
      - Carton Product B

    Includes:
      - Customer bottles
      - Retailer bottles
      - Distributor bottles
      - Retailer cartons
      - Distributor cartons
    """

    print("\n" + "=" * 70)
    print("EXACT VOUCHER VALUE COUNTS")
    print("=" * 70)

    # ============================================================
    # GROUPS
    # ============================================================

    groups = {
        "Bottle Product A": [],
        "Bottle Product B": [],
        "Carton Product A": [],
        "Carton Product B": []
    }

    # ============================================================
    # CLASSIFY SOLVER VARIABLES
    # ============================================================

    for name, var in all_lp_vouchers.items():

        if var.value() is None:
            continue

        value = int(round(var.value()))

        # --------------------------------------------------------
        # BOTTLES
        # Customer + Retailer + Distributor
        # --------------------------------------------------------

        if (
            name.startswith("cust_bottle_")
            or name.startswith("ret_bottle_")
            or name.startswith("dist_bottle_")
        ):

            if "_A_" in name:
                groups["Bottle Product A"].append(value)

            elif "_B_" in name:
                groups["Bottle Product B"].append(value)

        # --------------------------------------------------------
        # CARTONS
        # Retailer + Distributor
        # --------------------------------------------------------

        elif (
            name.startswith("ret_carton_")
            or name.startswith("dist_carton_")
        ):

            if "_A_" in name:
                groups["Carton Product A"].append(value)

            elif "_B_" in name:
                groups["Carton Product B"].append(value)

    # ============================================================
    # PRINT RESULTS
    # ============================================================

    for group_name, values in groups.items():

        print("\n" + group_name)
        print("-" * 45)

        if not values:
            print("No vouchers.")
            continue

        # Count occurrences of each voucher value
        counts = Counter(values)

        # --------------------------------------------------------
        # EXACT COUNT FOR EVERY VALUE
        # --------------------------------------------------------

        for value in sorted(counts):
            print(
                f"Value {value}: "
                f"{counts[value]} vouchers"
            )

        # --------------------------------------------------------
        # SUMMARY
        # --------------------------------------------------------

        print("-" * 45)

        print(
            f"Total vouchers: "
            f"{len(values)}"
        )

        print(
            f"Distinct values used: "
            f"{len(counts)}"
        )

        print(
            f"Values used: "
            f"{sorted(counts.keys())}"
        )

        print(
            f"Sum: "
            f"{sum(values)}"
        )

        print(
            f"Average: "
            f"{sum(values) / len(values):.3f}"
        )


def print_voucher_value_distribution(all_lp_vouchers):
    """
    Print how many vouchers received each integer value,
    grouped by customer / retailer / distributor and
    bottle / carton / product.
    """

    print("\n")
    print("=" * 70)
    print("VOUCHER VALUE DISTRIBUTION")
    print("=" * 70)

    groups = {
        "Customer Bottle A": [],
        "Customer Bottle B": [],
        "Retailer Bottle A": [],
        "Retailer Bottle B": [],
        "Distributor Bottle A": [],
        "Distributor Bottle B": [],
        "Retailer Carton A": [],
        "Retailer Carton B": [],
        "Distributor Carton A": [],
        "Distributor Carton B": [],
    }

    # ------------------------------------------------------------
    # Classify every voucher variable by its ACTUAL name prefix.
    # ------------------------------------------------------------

    for name, var in all_lp_vouchers.items():

        if name.startswith("cust_bottle_"):
            if "_A_" in name:
                groups["Customer Bottle A"].append(var)
            elif "_B_" in name:
                groups["Customer Bottle B"].append(var)

        elif name.startswith("ret_bottle_"):
            if "_A_" in name:
                groups["Retailer Bottle A"].append(var)
            elif "_B_" in name:
                groups["Retailer Bottle B"].append(var)

        elif name.startswith("dist_bottle_"):
            if "_A_" in name:
                groups["Distributor Bottle A"].append(var)
            elif "_B_" in name:
                groups["Distributor Bottle B"].append(var)

        elif name.startswith("ret_carton_"):
            if "_A_" in name:
                groups["Retailer Carton A"].append(var)
            elif "_B_" in name:
                groups["Retailer Carton B"].append(var)

        elif name.startswith("dist_carton_"):
            if "_A_" in name:
                groups["Distributor Carton A"].append(var)
            elif "_B_" in name:
                groups["Distributor Carton B"].append(var)

    # Print each group
    for group_name, variables in groups.items():

        print()
        print(group_name)
        print("-" * 45)

        if not variables:
            print("No vouchers found.")
            continue

        values = []

        for var in variables:
            value = var.value()

            if value is not None:
                values.append(int(round(value)))

        if not values:
            print("No solved values available.")
            continue

        counts = Counter(values)

        for value in sorted(counts):
            print(f"Value {value}: {counts[value]} vouchers")

        print(f"Total: {len(values)} vouchers")
        print(f"Sum:   {sum(values):,}")


# ===================== EXECUTION MODES =====================

def build_complete_model():
    """
    Build the complete base MILP.

    This function contains the SAME model-building sequence that
    previously lived directly inside the main block.

    Returns:
        prob
        bottle_vars
        carton_vars
        all_lp_vouchers
        customer_total
        retailer_total
        distributor_total
        retailer_carton_total
        distributor_carton_total
    """

    # ============================================================
    # CREATE CUSTOMER BOTTLE VOUCHERS
    # ============================================================

    customer_vouchers, customer_total = (
        create_customer_bottle_vouchers(customers)
    )

    # ============================================================
    # CREATE RETAILER BOTTLE VOUCHERS
    # ============================================================

    retailer_vouchers, retailer_total = (
        create_retailer_bottle_vouchers(retailers)
    )

    # ============================================================
    # CREATE DISTRIBUTOR BOTTLE VOUCHERS
    # ============================================================

    distributor_vouchers, distributor_total = (
        create_distributor_bottle_vouchers(distributors)
    )

    # ============================================================
    # CREATE RETAILER CARTON VOUCHERS
    # ============================================================

    retailer_carton_vouchers, retailer_carton_total = (
        create_retailer_carton_vouchers(retailers)
    )

    # ============================================================
    # CREATE DISTRIBUTOR CARTON VOUCHERS
    # ============================================================

    distributor_carton_vouchers, distributor_carton_total = (
        create_distributor_carton_vouchers(distributors)
    )

    # ============================================================
    # FLATTEN ALL VOUCHERS FOR LP
    # ============================================================

    all_lp_vouchers = flatten_all_vouchers(
        customer_vouchers,
        retailer_vouchers,
        distributor_vouchers,
        retailer_carton_vouchers,
        distributor_carton_vouchers
    )

    # Make this global because sanity_check_feasibility()
    # intentionally reads all_lp_vouchers from module scope.
    globals()["all_lp_vouchers"] = all_lp_vouchers

    # ============================================================
    # PARAMETER DIAGNOSTIC
    # ============================================================
    #
    # These are INDIVIDUAL voucher bounds:
    #     Retailer Carton A: 20..27
    #
    # These are SUM bounds:
    #     Retailer Carton A sum: 20..3,500,000
    #
    # Keeping these separate is critical.
    # ============================================================

    print("\nCurrent carton parameters:")
    print(
        f"  Retailer Carton A individual: "
        f"[{RETAILER_CARTON_A_LOW}, {RETAILER_CARTON_A_HIGH}]"
    )
    print(
        f"  Retailer Carton A SUM: "
        f"[{SumRETAILER_CARTON_A_LOW}, {SumRETAILER_CARTON_A_HIGH}]"
    )
    print(
        f"  Retailer Carton B individual: "
        f"[{RETAILER_CARTON_B_LOW}, {RETAILER_CARTON_B_HIGH}]"
    )
    print(
        f"  Retailer Carton B SUM: "
        f"[{SumRETAILER_CARTON_B_LOW}, {SumRETAILER_CARTON_B_HIGH}]"
    )
    print(
        f"  Distributor Carton A individual: "
        f"[{DISTRIBUTOR_CARTON_A_LOW}, {DISTRIBUTOR_CARTON_A_HIGH}]"
    )
    print(
        f"  Distributor Carton A SUM: "
        f"[{SumDISTRIBUTOR_CARTON_A_LOW}, {SumDISTRIBUTOR_CARTON_A_HIGH}]"
    )
    print(
        f"  Distributor Carton B individual: "
        f"[{DISTRIBUTOR_CARTON_B_LOW}, {DISTRIBUTOR_CARTON_B_HIGH}]"
    )
    print(
        f"  Distributor Carton B SUM: "
        f"[{SumDISTRIBUTOR_CARTON_B_LOW}, {SumDISTRIBUTOR_CARTON_B_HIGH}]"
    )

    # ============================================================
    # BUILD LP + ALL SUM CONSTRAINTS
    # ============================================================

    prob, bottle_vars, carton_vars = (
        build_problem_with_sum_constraints(
            all_lp_vouchers
        )
    )

    return (
        prob,
        bottle_vars,
        carton_vars,
        all_lp_vouchers,
        customer_total,
        retailer_total,
        distributor_total,
        retailer_carton_total,
        distributor_carton_total
    )


def verify_complete_feasible_solution(prob):
    """
    Directly verify every explicit PuLP constraint after the
    feasibility solve.

    This is an additional verification layer. The actual feasibility
    decision comes from CBC solving the complete model.
    """

    violations = []
    tolerance = 1e-6

    for name, constraint in prob.constraints.items():

        constraint_value = value(constraint)

        if constraint.sense == LpConstraintGE:

            if constraint_value < -tolerance:
                violations.append(
                    (name, constraint_value, ">= 0")
                )

        elif constraint.sense == LpConstraintLE:

            if constraint_value > tolerance:
                violations.append(
                    (name, constraint_value, "<= 0")
                )

        elif constraint.sense == LpConstraintEQ:

            if abs(constraint_value) > tolerance:
                violations.append(
                    (name, constraint_value, "= 0")
                )

    print("\n" + "=" * 70)
    print("FULL CONSTRAINT VERIFICATION")
    print("=" * 70)

    print(
        f"\nExplicit PuLP constraints checked: "
        f"{len(prob.constraints):,}"
    )

    print(
        f"Violations found: {len(violations):,}"
    )

    if violations:

        print("\nFirst violations:")

        for violation in violations[:20]:
            print(
                f"  {violation[0]}: "
                f"value={violation[1]:.6f}, "
                f"required {violation[2]}"
            )

        return False

    print(
        "\nALL EXPLICIT PU LP CONSTRAINTS ARE SATISFIED."
    )

    return True


def plot_full_model_projection(
    prob,
    bottle_vars,
    carton_vars
):
    """
    Plot a 2-D projection of a feasible solution produced by the
    COMPLETE MILP.

    The complete feasible set itself lives in many dimensions and
    cannot be displayed faithfully in 2-D.

    Therefore:
        X = total bottle voucher value
        Y = total carton voucher value

    The feasibility result itself is NOT based on the graph.
    CBC has already checked the complete model.
    """

    import matplotlib.pyplot as plt

    bottle_total = sum(
        value(v)
        for v in bottle_vars
    )

    carton_total = sum(
        value(v)
        for v in carton_vars
    )

    total_value = bottle_total + carton_total

    bottle_min = -prob.constraints[
        "Bottle_Sum_Min"
    ].constant

    bottle_max = -prob.constraints[
        "Bottle_Sum_Max"
    ].constant

    carton_min = -prob.constraints[
        "Carton_Sum_Min"
    ].constant

    carton_max = -prob.constraints[
        "Carton_Sum_Max"
    ].constant

    total_min = -prob.constraints[
        "Total_Sum_Min"
    ].constant

    total_max = -prob.constraints[
        "Total_Sum_Max"
    ].constant

    print("\n" + "=" * 70)
    print("2-D FEASIBLE-SOLUTION PROJECTION")
    print("=" * 70)

    print(
        f"\nBottle total from feasible solution: "
        f"{bottle_total:,.0f}"
    )

    print(
        f"Carton total from feasible solution: "
        f"{carton_total:,.0f}"
    )

    print(
        f"Overall total from feasible solution: "
        f"{total_value:,.0f}"
    )

    plt.figure(figsize=(11, 8))

    # Aggregate rectangle from the actual model constraints.
    plt.fill_between(
        [bottle_min, bottle_max],
        carton_min,
        carton_max,
        alpha=0.25,
        label="Aggregate sum-constraint region"
    )

    # Overall total minimum and maximum boundaries.
    x_line = [
        bottle_min,
        bottle_max
    ]

    plt.plot(
        x_line,
        [
            total_min - x
            for x in x_line
        ],
        linestyle="--",
        linewidth=1.5,
        label=f"Total = {total_min:.0f}"
    )

    plt.plot(
        x_line,
        [
            total_max - x
            for x in x_line
        ],
        linestyle="--",
        linewidth=1.5,
        label=f"Total = {total_max:.0f}"
    )

    # Actual feasible point returned by the COMPLETE model.
    plt.scatter(
        [bottle_total],
        [carton_total],
        s=110,
        zorder=5,
        label="Feasible solution from complete MILP"
    )

    plt.xlabel(
        "Total Bottle Voucher Value",
        fontsize=13
    )

    plt.ylabel(
        "Total Carton Voucher Value",
        fontsize=13
    )

    plt.title(
        "Complete MILP Feasibility — 2-D Projection",
        fontsize=16
    )

    plt.grid(True, alpha=0.3)
    plt.legend()

    plt.tight_layout()
    plt.show()



def plot_all_26_constraints(prob):
    """
    FIGURE 2 — ALL 26 EXPLICIT CONSTRAINTS.

    Uses the SAME feasible solution already found by CBC.
    No second solve is performed.

    For every constraint:
        Required = RHS and relation
        Solution = actual LHS at the CBC solution
        Slack    = distance from the constraint boundary

    Slack convention:
        <= : RHS - LHS
        >= : LHS - RHS
        =  : -abs(LHS - RHS)

    Positive slack  -> feasible with room remaining
    Zero slack      -> binding/tight
    Negative slack  -> violated
    """

    import matplotlib.pyplot as plt
    import numpy as np

    tolerance = 1e-6
    rows = []

    for number, (name, constraint) in enumerate(
        prob.constraints.items(),
        start=1
    ):
        # PuLP stores LHS + constant sense 0.
        lhs = value(constraint) - constraint.constant
        rhs = -constraint.constant

        if constraint.sense == LpConstraintLE:
            relation = "<="
            slack = rhs - lhs
        elif constraint.sense == LpConstraintGE:
            relation = ">="
            slack = lhs - rhs
        else:
            relation = "="
            slack = -abs(lhs - rhs)

        feasible = slack >= -tolerance

        rows.append(
            {
                "number": number,
                "name": name,
                "relation": relation,
                "rhs": rhs,
                "lhs": lhs,
                "slack": slack,
                "feasible": feasible
            }
        )

    print("\n" + "=" * 120)
    print("FIGURE 2 — ALL 26 EXPLICIT CONSTRAINTS")
    print("=" * 120)

    print(
        f"\n{'#':>3}  {'Constraint':<48} "
        f"{'Required':>18} {'Solution':>18} "
        f"{'Slack':>18} {'Status':>12}"
    )
    print("-" * 120)

    for row in rows:
        required = f"{row['relation']} {row['rhs']:,.2f}"
        status = "FEASIBLE" if row["feasible"] else "VIOLATED"

        print(
            f"{row['number']:>3}  "
            f"{row['name']:<48} "
            f"{required:>18} "
            f"{row['lhs']:>18,.2f} "
            f"{row['slack']:>18,.2f} "
            f"{status:>12}"
        )

    print("-" * 120)

    violations = [
        row for row in rows
        if not row["feasible"]
    ]

    binding = [
        row for row in rows
        if row["feasible"]
        and abs(row["slack"]) <= tolerance
    ]

    if violations:
        print(
            f"\n✗ {len(violations)} CONSTRAINT(S) VIOLATED:"
        )

        for row in violations:
            print(
                f"   {row['number']}. {row['name']} | "
                f"Required {row['relation']} {row['rhs']:,.2f} | "
                f"Solution {row['lhs']:,.2f} | "
                f"Slack {row['slack']:,.2f}"
            )
    else:
        print(
            f"\n✓ ALL {len(rows)} EXPLICIT CONSTRAINTS ARE SATISFIED."
        )

    print(
        f"Binding/tight constraints: {len(binding)}"
    )

    if binding:
        print("\nTight constraints:")
        for row in binding:
            print(
                f"   {row['number']}. {row['name']} "
                f"(slack = {row['slack']:,.2f})"
            )

    # ------------------------------------------------------------
    # FIGURE 2
    # One horizontal bar per constraint.
    # Zero is the feasibility boundary.
    # ------------------------------------------------------------

    names = [
        f"{row['number']}. {row['name']}"
        for row in rows
    ]

    slacks = np.array(
        [row["slack"] for row in rows],
        dtype=float
    )

    y = np.arange(len(rows))

    fig, ax = plt.subplots(
        figsize=(16, 12)
    )

    ax.axvline(
        0,
        linestyle="--",
        linewidth=1.5,
        label="Binding boundary (slack = 0)"
    )

    ax.barh(
        y,
        slacks,
        alpha=0.65
    )

    ax.scatter(
        slacks,
        y,
        s=45,
        zorder=3
    )

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8)

    ax.set_xlabel(
        "Slack — positive = room remaining, zero = binding, negative = violation",
        fontsize=11
    )

    ax.set_ylabel(
        "Model constraint",
        fontsize=11
    )

    ax.set_title(
        "Figure 2 — All 26 Explicit Constraints and Their Slack",
        fontsize=16
    )

    ax.grid(
        axis="x",
        alpha=0.25
    )

    ax.invert_yaxis()
    ax.legend()

    plt.tight_layout()
    plt.show()
    plt.close()

    return rows

def run_plot_mode():
    """
    PLOT MODE

    1. Build complete model.
    2. Include every constraint created by the model.
    3. Do NOT add diversity objective.
    4. Ask CBC for one feasible solution.
    5. Verify every explicit constraint.
    6. Plot the resulting 2-D projection.
    7. STOP.
    """

    print("\n" + "=" * 70)
    print("MODE: FEASIBILITY + PLOT")
    print("=" * 70)

    (
        prob,
        bottle_vars,
        carton_vars,
        all_lp_vouchers,
        customer_total,
        retailer_total,
        distributor_total,
        retailer_carton_total,
        distributor_carton_total
    ) = build_complete_model()

    print("\n" + "=" * 70)
    print("COMPLETE MODEL SIZE")
    print("=" * 70)

    print(
        f"\nVariables:   {len(prob.variables()):,}"
    )

    print(
        f"Constraints: {len(prob.constraints):,}"
    )

    # Remove the optimization objective. This is a PURE feasibility
    # solve. We do not add the diversity objective in plot mode.
    prob.setObjective(
        LpAffineExpression()
    )

    prob.sense = LpMinimize

    print("\n" + "=" * 70)
    print("CHECKING COMPLETE MODEL FEASIBILITY")
    print("=" * 70)

    print(
        "\nCBC is being used only to find ONE feasible solution."
    )

    print(
        "The diversity objective is NOT being optimized."
    )

    status = prob.solve(
        PULP_CBC_CMD(msg=1)
    )

    print("\n" + "=" * 70)
    print("FEASIBILITY RESULT")
    print("=" * 70)

    print(
        f"\nStatus: {LpStatus[status]}"
    )

    if LpStatus[status] not in (
        "Optimal",
        "Feasible"
    ):

        print(
            "\nRESULT: COMPLETE MODEL IS NOT FEASIBLE."
        )

        print(
            "\nDO NOT run SOLVE mode until the model is fixed."
        )

        return

    print(
        "\nRESULT: COMPLETE MODEL IS FEASIBLE."
    )

    print(
        "CBC found a solution satisfying the complete model."
    )

    # Verify every explicit constraint.
    if not verify_complete_feasible_solution(prob):

        print(
            "\nVerification failed."
        )

        print(
            "DO NOT proceed to optimization."
        )

        return

    # Figure 1: 2-D projection of the complete-model solution.
    plot_full_model_projection(
        prob,
        bottle_vars,
        carton_vars
    )

    # Figure 2: ALL 26 explicit constraints with actual
    # Required / Solution / Slack / Status.
    #
    # IMPORTANT: this does NOT solve the MILP again.
    # It uses the exact same feasible solution above.
    plot_all_26_constraints(prob)



def run_solve_mode():
    """
    SOLVE MODE

    1. Build complete model.
    2. Add the existing diversity objective.
    3. Run CBC.
    4. Print the optimal solution.

    No plotting is performed.
    """

    print("\n" + "=" * 70)
    print("MODE: OPTIMIZE")
    print("=" * 70)

    (
        prob,
        bottle_vars,
        carton_vars,
        all_lp_vouchers,
        customer_total,
        retailer_total,
        distributor_total,
        retailer_carton_total,
        distributor_carton_total
    ) = build_complete_model()

    # Keep the existing sanity check from the original code.
    sanity_check_feasibility(
        bottle_vars,
        carton_vars
    )

    # ============================================================
    # ADD EXISTING DIVERSITY OBJECTIVE
    # ============================================================

    prob = add_diversity_objective(
        prob,
        all_lp_vouchers,
        lambda_weight=LAMBDA_WEIGHT
    )

    # ============================================================
    # SOLVE
    # ============================================================

    print("\n" + "=" * 70)
    print("SOLVING INTEGER DIVERSITY MAXIMIZATION LP")
    print("=" * 70)

    status = prob.solve(
        PULP_CBC_CMD(msg=1)
    )

    # ============================================================
    # SOLVER STATUS
    # ============================================================

    print(
        f"\nStatus: {LpStatus[prob.status]}"
    )

    # ============================================================
    # OPTIMAL SOLUTION
    # ============================================================

    if LpStatus[prob.status] == "Optimal":

        bottle_vals = [
            int(round(v.value()))
            for v in bottle_vars
        ]

        carton_vals = [
            int(round(v.value()))
            for v in carton_vars
        ]

        print("\n" + "=" * 70)
        print("OPTIMIZED SUMMARY")
        print("=" * 70)

        # --------------------------------------------------------
        # BOTTLES
        # --------------------------------------------------------

        print("\nBOTTLES")

        print(
            f"  Count: {len(bottle_vals)}"
        )

        print(
            f"  Sum: {sum(bottle_vals)}"
        )

        print(
            f"  Min: {min(bottle_vals)}"
        )

        print(
            f"  Max: {max(bottle_vals)}"
        )

        print(
            f"  Average: "
            f"{sum(bottle_vals) / len(bottle_vals):.3f}"
        )

        # --------------------------------------------------------
        # CARTONS
        # --------------------------------------------------------

        print("\nCARTONS")

        print(
            f"  Count: {len(carton_vals)}"
        )

        print(
            f"  Sum: {sum(carton_vals)}"
        )

        print(
            f"  Min: {min(carton_vals)}"
        )

        print(
            f"  Max: {max(carton_vals)}"
        )

        print(
            f"  Average: "
            f"{sum(carton_vals) / len(carton_vals):.3f}"
        )

        # --------------------------------------------------------
        # EXACT VALUE COUNTS
        # --------------------------------------------------------

        print_value_counts(
            all_lp_vouchers
        )

        # --------------------------------------------------------
        # OBJECTIVE VALUE
        # --------------------------------------------------------

        print("\n" + "=" * 70)
        print("OBJECTIVE VALUE")
        print("=" * 70)

        print(
            f"{value(prob.objective):.6f}"
        )

    else:

        print(
            "\nNo optimal solution was found."
        )

        print(
            f"Solver status: "
            f"{LpStatus[prob.status]}"
        )

    # ============================================================
    # FINAL SUMMARY
    # ============================================================

    print("\n" + "=" * 70)
    print("FINAL SUMMARY")
    print("=" * 70)

    print(
        f"Customer bottle vouchers: "
        f"{customer_total}"
    )

    print(
        f"Retailer bottle vouchers: "
        f"{retailer_total}"
    )

    print(
        f"Distributor bottle vouchers: "
        f"{distributor_total}"
    )

    print(
        f"Retailer carton vouchers: "
        f"{retailer_carton_total}"
    )

    print(
        f"Distributor carton vouchers: "
        f"{distributor_carton_total}"
    )

    print("-" * 70)

    print(
        f"Total bottle vouchers: "
        f"{len(bottle_vars)}"
    )

    print(
        f"Total carton vouchers: "
        f"{len(carton_vars)}"
    )

    print(
        f"Total vouchers: "
        f"{len(all_lp_vouchers)}"
    )

    print(
        "Objective: MAXIMIZE distinct voucher values"
    )


# ===================== MAIN EXECUTION =====================

if __name__ == "__main__":
    # ------------------------------------------------------------
    # NORMAL EXECUTION
    #
    # Running:
    #
    #     python vouchers.py
    #
    # automatically:
    #   1. builds the complete MILP
    #   2. finds one feasible solution
    #   3. checks all 26 explicit constraints
    #   4. prints Required / Solution / Slack / Status
    #   5. opens the feasibility plots directly
    #
    # No plot trigger and no saved plot files are required.
    #
    # The existing "solve" command remains available for the
    # optimization run:
    #
    #     python vouchers.py solve
    # ------------------------------------------------------------

    if len(sys.argv) > 1 and sys.argv[1].lower() == "solve":
        run_solve_mode()
    else:
        run_plot_mode()

    print_voucher_value_distribution(all_lp_vouchers)
