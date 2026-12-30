"""Every method the runner can evaluate, with its group.

Groups: `reference` (history-free or trivial), `trajectory` (reads the
session prefix), `oracle` (given information a real system would not have; a
ceiling, not a baseline). `SPARSE` methods call an external LLM and run only
on the subsample of sessions and prefixes.
"""
from __future__ import annotations

from . import controls, exemplar, llm, methods, miners, recognition, sequence, smc

METHODS = {
    **methods.METHODS,
    'insight_generic': miners.m_insight_generic,
    'subgroup_beam': miners.m_subgroup_beam,
    'aide_tree': exemplar.m_aide_tree,
    'dsm_box': exemplar.m_dsm_box,
    'markov': sequence.m_markov,
    'gru': sequence.m_gru,
    'transformer': sequence.m_transformer,
    'markov_same': sequence.m_markov_same,
    'gru_same': sequence.m_gru_same,
    'transformer_same': sequence.m_transformer_same,
    'goal_recog': recognition.m_goal_recog,
    'goal_recog_matched': recognition.m_goal_recog_matched,
    'goal_recog_nopeers': recognition.m_goal_recog_nopeers,
    'smc_32': smc.m_smc_32,
    'smc_128': smc.m_smc_128,
    'smc_512': smc.m_smc_512,
    'smc_128_nonull': smc.m_smc_128_nonull,
    'smc_128_fixedbeta': smc.m_smc_128_fixedbeta,
    'llm_log': llm.m_llm_log,
    'llm_goal': llm.m_llm_goal,
}

# goal_recog over a named proposer's pool: `recog@P0` (unlimited) and `recog@P0:B16` (16 scans).
# A suffix `:g<gamma>` weights the pool's data evidence as a prior, and `:n` adds the "no destination"
# hypothesis (see recognition.recog_method and _recognise).
BUDGETS = (4, 8, 16, 32, 64, 128)
GAMMAS = (0.5, 1, 2, 4)


def _add_recog():
    from .proposal import PROPOSERS
    for p in PROPOSERS:
        for null in (False, True):
            n = ':n' if null else ''
            METHODS[f'recog@{p}{n}'] = recognition.recog_method(p, None, null=null)
            for b in BUDGETS:
                METHODS[f'recog@{p}:B{b}{n}'] = recognition.recog_method(p, b, null=null)
                for g in GAMMAS:
                    METHODS[f'recog@{p}:B{b}:g{g}{n}'] = recognition.recog_method(p, b, float(g), null)


_add_recog()


def _add_rerank():
    """`recog@<proposer>:B<n>:g2:L`: the pool scored by the learned reranker (rerank.py)."""
    from . import rerank
    for p in ('P0', 'P1', 'Pmix'):
        for b in BUDGETS:
            METHODS[f'recog@{p}:B{b}:g2:L'] = rerank.rerank_method(p, b, 2.0)


_add_rerank()

# Controls (controls.py): goal_recog's pool ranked by predicate overlap with the visited states. They
# run only when named, so a sweep without --methods is the sweep it was before they existed.
CONTROLS = {'pool_overlap': controls.m_pool_overlap, **controls.VARIANTS}
METHODS.update(CONTROLS)

GROUP = {name: 'trajectory' for name in METHODS}
GROUP.update({m: 'reference' for m in ('random', 'current', 'crowd', 'insight_global', 'insight_generic',
                                        'subgroup_beam')})
GROUP.update({m: 'oracle' for m in ('goal_recog_matched', 'llm_goal', 'markov_same', 'gru_same',
                                     'transformer_same')})

ORACLE = {m for m, g in GROUP.items() if g == 'oracle'}
SPARSE = {'llm_log', 'llm_goal'}
NEEDS_MODELS = {'markov', 'gru', 'transformer', 'markov_same', 'gru_same', 'transformer_same'}
# Ablations and controls: run only when named.
ABLATIONS = {'goal_recog_nopeers'}
DEFAULT = [m for m in METHODS if m not in SPARSE and m not in ABLATIONS and m not in CONTROLS and '@' not in m]
