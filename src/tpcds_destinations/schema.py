"""The fact view the benchmark exposes, attribute provenance, and the predicate vocabulary.

The view denormalises store_sales against its dimensions plus one snowflake
hop (household_demographics -> income_band). Categorical attributes are text,
measures are doubles, and `row_id` orders rows by the store_sales key.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import math

import numpy as np
import pandas as pd

from query_data_predictor.react_ida_gonogo import Atom


@dataclass(frozen=True)
class Attribute:
    name: str
    table: str
    depth: int  # joins from the fact table: 0 = fact, 1 = dimension, 2+ = further hops
    numeric: bool = False


ATTRIBUTES = [
    Attribute('i_category', 'item', 1), Attribute('i_class', 'item', 1),
    Attribute('i_size', 'item', 1), Attribute('i_color', 'item', 1),
    Attribute('d_year', 'date_dim', 1), Attribute('d_moy', 'date_dim', 1),
    Attribute('d_qoy', 'date_dim', 1), Attribute('d_day_name', 'date_dim', 1),
    Attribute('s_store_name', 'store', 1),
    Attribute('c_preferred_cust_flag', 'customer', 1), Attribute('c_birth_month', 'customer', 1),
    Attribute('ca_state', 'customer_address', 1), Attribute('ca_location_type', 'customer_address', 1),
    Attribute('ca_gmt_offset', 'customer_address', 1),
    Attribute('cd_gender', 'customer_demographics', 1), Attribute('cd_marital_status', 'customer_demographics', 1),
    Attribute('cd_education_status', 'customer_demographics', 1),
    Attribute('cd_credit_rating', 'customer_demographics', 1), Attribute('cd_dep_count', 'customer_demographics', 1),
    Attribute('hd_buy_potential', 'household_demographics', 1),
    Attribute('hd_vehicle_count', 'household_demographics', 1), Attribute('hd_dep_count', 'household_demographics', 1),
    Attribute('ib_lower_bound', 'income_band', 2),
    Attribute('ss_quantity', 'store_sales', 0, True), Attribute('ss_sales_price', 'store_sales', 0, True),
    Attribute('ss_net_profit', 'store_sales', 0, True), Attribute('ss_ext_discount_amt', 'store_sales', 0, True),
]
NARROW = [a.name for a in ATTRIBUTES]

# Tier A ("wide"): more dimensions, and attributes two or three joins away through the customer
# (their current household, income band, demographics and address, first purchase, other
# channels) and through store returns. Depth counts joins from the fact table.
WIDE_EXTRA = [
    Attribute('t_hour', 'time_dim', 1), Attribute('t_shift', 'time_dim', 1),
    Attribute('t_meal_time', 'time_dim', 1),
    Attribute('p_channel_dmail', 'promotion', 1),
    Attribute('i_brand', 'item', 1), Attribute('i_manager_id', 'item', 1), Attribute('i_units', 'item', 1),
    Attribute('s_market_id', 'store', 1), Attribute('s_hours', 'store', 1),
    Attribute('ch_buy_potential', 'customer.household_demographics', 2),
    Attribute('ch_vehicle_count', 'customer.household_demographics', 2),
    Attribute('ch_dep_count', 'customer.household_demographics', 2),
    Attribute('cib_lower_bound', 'customer.household_demographics.income_band', 3),
    Attribute('ccd_marital_status', 'customer.customer_demographics', 2),
    Attribute('ccd_education_status', 'customer.customer_demographics', 2),
    Attribute('ccd_credit_rating', 'customer.customer_demographics', 2),
    Attribute('cca_state', 'customer.customer_address', 2),
    Attribute('cca_location_type', 'customer.customer_address', 2),
    Attribute('cfs_year', 'customer.date_dim', 2),
    Attribute('c_web_buyer', 'customer.web_sales', 2), Attribute('c_catalog_buyer', 'customer.catalog_sales', 2),
    Attribute('sr_returned', 'store_returns', 1), Attribute('r_reason_desc', 'store_returns.reason', 2),
]
ATTRIBUTES = ATTRIBUTES + WIDE_EXTRA
VIEWS = {'narrow': NARROW, 'A': NARROW + [a.name for a in WIDE_EXTRA]}

BY_NAME = {a.name: a for a in ATTRIBUTES}
CATEGORICAL = [a.name for a in ATTRIBUTES if not a.numeric]
NUMERIC = [a.name for a in ATTRIBUTES if a.numeric]

# Foreign keys the planter may rewrite, and the exposed attributes each one carries.
FK_ATTRIBUTES = {
    'ss_cdemo_sk': ['cd_gender', 'cd_marital_status', 'cd_education_status', 'cd_credit_rating', 'cd_dep_count'],
    'ss_hdemo_sk': ['hd_buy_potential', 'hd_vehicle_count', 'hd_dep_count', 'ib_lower_bound'],
}

FACT_SQL = """
SELECT (row_number() OVER (ORDER BY ss_ticket_number, ss_item_sk) - 1)::BIGINT AS row_id,
       ss_item_sk, ss_sold_date_sk, ss_customer_sk, ss_cdemo_sk, ss_hdemo_sk, ss_addr_sk, ss_store_sk,
       ss_quantity::DOUBLE AS ss_quantity, ss_sales_price::DOUBLE AS ss_sales_price,
       ss_net_profit::DOUBLE AS ss_net_profit, ss_ext_discount_amt::DOUBLE AS ss_ext_discount_amt
FROM store_sales
ORDER BY row_id
"""

# Maps a fact table with the FACT_SQL columns to the exposed view.
WIDE_SQL = """
SELECT f.row_id,
       i.i_category::VARCHAR AS i_category, i.i_class::VARCHAR AS i_class, i.i_size::VARCHAR AS i_size,
       i.i_color::VARCHAR AS i_color,
       d.d_year::VARCHAR AS d_year, d.d_moy::VARCHAR AS d_moy, d.d_qoy::VARCHAR AS d_qoy,
       d.d_day_name::VARCHAR AS d_day_name,
       s.s_store_name::VARCHAR AS s_store_name,
       c.c_preferred_cust_flag::VARCHAR AS c_preferred_cust_flag, c.c_birth_month::VARCHAR AS c_birth_month,
       ca.ca_state::VARCHAR AS ca_state, ca.ca_location_type::VARCHAR AS ca_location_type,
       ca.ca_gmt_offset::VARCHAR AS ca_gmt_offset,
       cd.cd_gender::VARCHAR AS cd_gender, cd.cd_marital_status::VARCHAR AS cd_marital_status,
       cd.cd_education_status::VARCHAR AS cd_education_status, cd.cd_credit_rating::VARCHAR AS cd_credit_rating,
       cd.cd_dep_count::VARCHAR AS cd_dep_count,
       hd.hd_buy_potential::VARCHAR AS hd_buy_potential, hd.hd_vehicle_count::VARCHAR AS hd_vehicle_count,
       hd.hd_dep_count::VARCHAR AS hd_dep_count,
       ib.ib_lower_bound::VARCHAR AS ib_lower_bound,
       f.ss_quantity, f.ss_sales_price, f.ss_net_profit, f.ss_ext_discount_amt
FROM {fact} f
LEFT JOIN item i ON f.ss_item_sk = i.i_item_sk
LEFT JOIN date_dim d ON f.ss_sold_date_sk = d.d_date_sk
LEFT JOIN store s ON f.ss_store_sk = s.s_store_sk
LEFT JOIN customer c ON f.ss_customer_sk = c.c_customer_sk
LEFT JOIN customer_address ca ON f.ss_addr_sk = ca.ca_address_sk
LEFT JOIN customer_demographics cd ON f.ss_cdemo_sk = cd.cd_demo_sk
LEFT JOIN household_demographics hd ON f.ss_hdemo_sk = hd.hd_demo_sk
LEFT JOIN income_band ib ON hd.hd_income_band_sk = ib.ib_income_band_sk
ORDER BY f.row_id
"""

FACT_SQL_A = """
SELECT (row_number() OVER (ORDER BY ss_ticket_number, ss_item_sk) - 1)::BIGINT AS row_id,
       ss_item_sk, ss_ticket_number, ss_sold_date_sk, ss_sold_time_sk, ss_promo_sk, ss_customer_sk, ss_cdemo_sk,
       ss_hdemo_sk, ss_addr_sk, ss_store_sk,
       ss_quantity::DOUBLE AS ss_quantity, ss_sales_price::DOUBLE AS ss_sales_price,
       ss_net_profit::DOUBLE AS ss_net_profit, ss_ext_discount_amt::DOUBLE AS ss_ext_discount_amt
FROM store_sales
ORDER BY row_id
"""

# Customer-level attributes, keyed by customer: what rewriting ss_customer_sk changes.
CUSTOMER_SQL = """
SELECT c.c_customer_sk AS k,
       c.c_preferred_cust_flag::VARCHAR AS c_preferred_cust_flag, c.c_birth_month::VARCHAR AS c_birth_month,
       chd.hd_buy_potential::VARCHAR AS ch_buy_potential, chd.hd_vehicle_count::VARCHAR AS ch_vehicle_count,
       chd.hd_dep_count::VARCHAR AS ch_dep_count, cib.ib_lower_bound::VARCHAR AS cib_lower_bound,
       ccd.cd_marital_status::VARCHAR AS ccd_marital_status,
       ccd.cd_education_status::VARCHAR AS ccd_education_status,
       ccd.cd_credit_rating::VARCHAR AS ccd_credit_rating,
       cca.ca_state::VARCHAR AS cca_state, cca.ca_location_type::VARCHAR AS cca_location_type,
       fsd.d_year::VARCHAR AS cfs_year,
       CASE WHEN w.k IS NULL THEN 'N' ELSE 'Y' END AS c_web_buyer,
       CASE WHEN cs.k IS NULL THEN 'N' ELSE 'Y' END AS c_catalog_buyer
FROM customer c
LEFT JOIN household_demographics chd ON c.c_current_hdemo_sk = chd.hd_demo_sk
LEFT JOIN income_band cib ON chd.hd_income_band_sk = cib.ib_income_band_sk
LEFT JOIN customer_demographics ccd ON c.c_current_cdemo_sk = ccd.cd_demo_sk
LEFT JOIN customer_address cca ON c.c_current_addr_sk = cca.ca_address_sk
LEFT JOIN date_dim fsd ON c.c_first_sales_date_sk = fsd.d_date_sk
LEFT JOIN (SELECT DISTINCT ws_bill_customer_sk AS k FROM web_sales) w ON w.k = c.c_customer_sk
LEFT JOIN (SELECT DISTINCT cs_bill_customer_sk AS k FROM catalog_sales) cs ON cs.k = c.c_customer_sk
"""
CUSTOMER_ATTRIBUTES = ['c_preferred_cust_flag', 'c_birth_month', 'ch_buy_potential', 'ch_vehicle_count',
                       'ch_dep_count', 'cib_lower_bound', 'ccd_marital_status', 'ccd_education_status',
                       'ccd_credit_rating', 'cca_state', 'cca_location_type', 'cfs_year', 'c_web_buyer',
                       'c_catalog_buyer']

WIDE_SQL_A = """
SELECT f.row_id,
       i.i_category::VARCHAR AS i_category, i.i_class::VARCHAR AS i_class, i.i_size::VARCHAR AS i_size,
       i.i_color::VARCHAR AS i_color,
       d.d_year::VARCHAR AS d_year, d.d_moy::VARCHAR AS d_moy, d.d_qoy::VARCHAR AS d_qoy,
       d.d_day_name::VARCHAR AS d_day_name,
       s.s_store_name::VARCHAR AS s_store_name,
       cu.c_preferred_cust_flag, cu.c_birth_month,
       ca.ca_state::VARCHAR AS ca_state, ca.ca_location_type::VARCHAR AS ca_location_type,
       ca.ca_gmt_offset::VARCHAR AS ca_gmt_offset,
       cd.cd_gender::VARCHAR AS cd_gender, cd.cd_marital_status::VARCHAR AS cd_marital_status,
       cd.cd_education_status::VARCHAR AS cd_education_status, cd.cd_credit_rating::VARCHAR AS cd_credit_rating,
       cd.cd_dep_count::VARCHAR AS cd_dep_count,
       hd.hd_buy_potential::VARCHAR AS hd_buy_potential, hd.hd_vehicle_count::VARCHAR AS hd_vehicle_count,
       hd.hd_dep_count::VARCHAR AS hd_dep_count,
       ib.ib_lower_bound::VARCHAR AS ib_lower_bound,
       f.ss_quantity, f.ss_sales_price, f.ss_net_profit, f.ss_ext_discount_amt,
       t.t_hour::VARCHAR AS t_hour, t.t_shift::VARCHAR AS t_shift, t.t_meal_time::VARCHAR AS t_meal_time,
       p.p_channel_dmail::VARCHAR AS p_channel_dmail,
       i.i_brand::VARCHAR AS i_brand, i.i_manager_id::VARCHAR AS i_manager_id, i.i_units::VARCHAR AS i_units,
       s.s_market_id::VARCHAR AS s_market_id, s.s_hours::VARCHAR AS s_hours,
       cu.ch_buy_potential, cu.ch_vehicle_count, cu.ch_dep_count, cu.cib_lower_bound,
       cu.ccd_marital_status, cu.ccd_education_status, cu.ccd_credit_rating,
       cu.cca_state, cu.cca_location_type, cu.cfs_year, cu.c_web_buyer, cu.c_catalog_buyer,
       CASE WHEN sr.sr_item_sk IS NULL THEN 'N' ELSE 'Y' END AS sr_returned,
       r.r_reason_desc::VARCHAR AS r_reason_desc
FROM {fact} f
LEFT JOIN item i ON f.ss_item_sk = i.i_item_sk
LEFT JOIN date_dim d ON f.ss_sold_date_sk = d.d_date_sk
LEFT JOIN time_dim t ON f.ss_sold_time_sk = t.t_time_sk
LEFT JOIN promotion p ON f.ss_promo_sk = p.p_promo_sk
LEFT JOIN store s ON f.ss_store_sk = s.s_store_sk
LEFT JOIN ({customers}) cu ON f.ss_customer_sk = cu.k
LEFT JOIN customer_address ca ON f.ss_addr_sk = ca.ca_address_sk
LEFT JOIN customer_demographics cd ON f.ss_cdemo_sk = cd.cd_demo_sk
LEFT JOIN household_demographics hd ON f.ss_hdemo_sk = hd.hd_demo_sk
LEFT JOIN income_band ib ON hd.hd_income_band_sk = ib.ib_income_band_sk
LEFT JOIN store_returns sr ON f.ss_ticket_number = sr.sr_ticket_number AND f.ss_item_sk = sr.sr_item_sk
LEFT JOIN reason r ON sr.sr_reason_sk = r.r_reason_sk
ORDER BY f.row_id
"""

FK_ATTRIBUTES_A = {**FK_ATTRIBUTES, 'ss_customer_sk': CUSTOMER_ATTRIBUTES}

QUANTILES = (.1, .25, .5, .75, .9, .95, .99)


def round_sig(x: float, digits: int = 2) -> float:
    if x == 0 or not math.isfinite(x):
        return 0.0
    return round(x, -int(math.floor(math.log10(abs(x)))) + digits - 1)


@dataclass
class Vocabulary:
    """Values and thresholds that simulated analysts and methods may use in predicates.

    Fixed from the unplanted data, so it carries no information about plants.
    """
    values: dict[str, list[str]]
    thresholds: dict[str, list[float]]
    attributes: list[str] = field(default_factory=list)

    @classmethod
    def from_frame(cls, wide: pd.DataFrame, max_values: int = 120) -> 'Vocabulary':
        values, thresholds = {}, {}
        for name in CATEGORICAL:
            if name not in wide:  # an attribute of another view
                continue
            vc = wide[name].dropna().value_counts()
            if len(vc) >= 2:
                values[name] = sorted(vc.index[:max_values].astype(str))
        for name in NUMERIC:
            if name not in wide:
                continue
            q = wide[name].dropna().quantile(list(QUANTILES)).to_numpy()
            ts = sorted({round_sig(float(v)) for v in q})
            if len(ts) >= 2:
                thresholds[name] = ts
        return cls(values, thresholds, list(values) + list(thresholds))

    def to_json(self) -> dict:
        return {'values': self.values, 'thresholds': self.thresholds}

    @classmethod
    def from_json(cls, data: dict) -> 'Vocabulary':
        return cls(data['values'], {k: [float(x) for x in v] for k, v in data['thresholds'].items()},
                   list(data['values']) + list(data['thresholds']))

    def atoms(self, max_depth: int = 9) -> list[Atom]:
        out = []
        for name, vals in self.values.items():
            if BY_NAME[name].depth <= max_depth:
                out += [Atom(name, 'eq', v) for v in vals]
        for name, ts in self.thresholds.items():
            if BY_NAME[name].depth <= max_depth:
                out += [Atom(name, 'ge', repr(t)) for t in ts] + [Atom(name, 'lt', repr(t)) for t in ts]
        return out


def atom_sql(atom: Atom) -> str:
    """SQL for one predicate. Categorical terms are quoted text, numeric terms are numbers."""
    op = {'eq': '=', 'ne': '<>', 'gt': '>', 'ge': '>=', 'lt': '<', 'le': '<='}[atom.op]
    if BY_NAME[atom.field].numeric:
        if atom.op == 'ne':
            return f'({atom.field} IS NULL OR {atom.field} <> {float(atom.term)!r})'
        return f'{atom.field} {op} {float(atom.term)!r}'
    term = atom.term.replace("'", "''")
    if atom.op == 'ne':
        return f"({atom.field} IS NULL OR {atom.field} <> '{term}')"
    return f"{atom.field} {op} '{term}'"


def where_sql(atoms) -> str:
    atoms = sorted(atoms, key=lambda a: (a.field, a.op, a.term))
    return ' AND '.join(atom_sql(a) for a in atoms) if atoms else 'TRUE'


def atom_mask(frame: pd.DataFrame, atom: Atom) -> np.ndarray:
    """Pandas twin of atom_sql, used for panels and tests."""
    col = frame[atom.field]
    if BY_NAME[atom.field].numeric:
        v = float(atom.term)
        x = col.to_numpy(dtype=float)
        nan = np.isnan(x)
        with np.errstate(invalid='ignore'):
            m = {'eq': x == v, 'ne': x != v, 'gt': x > v, 'ge': x >= v, 'lt': x < v, 'le': x <= v}[atom.op]
        return (m | nan) if atom.op == 'ne' else (m & ~nan)
    eq = (col == atom.term).fillna(False).to_numpy(dtype=bool)
    if atom.op == 'eq':
        return eq
    if atom.op == 'ne':
        return ~eq
    raise ValueError(f'Unsupported categorical op {atom.op}')


def description_mask(frame: pd.DataFrame, atoms) -> np.ndarray:
    m = np.ones(len(frame), dtype=bool)
    for a in atoms:
        m &= atom_mask(frame, a)
    return m


def describe(atoms) -> str:
    atoms = sorted(atoms, key=lambda a: (a.field, a.op, a.term))
    return ' AND '.join(f'{a.field} {a.op} {a.term}' for a in atoms) or 'all rows'
