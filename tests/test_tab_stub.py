import polars as pl
import pytest

from great_tables import GT


def test_tab_stub_preserves_the_rows_of_summarized_groups():
    df = pl.DataFrame(
        {
            "region": ["A", "A", "B", "B"],
            "team": ["A", "B", "A", "B"],
            "split": ["A", "A", "B", "C"],
            "x": [1, 2, 3, 4],
        }
    )
    gt = GT(df, groupname_col="region")
    sums = {"Sum": pl.col("x").sum()}
    grouped = gt.summary_rows(fns=sums, groups="A")

    with pytest.raises(ValueError, match="summary_rows"):
        grouped.tab_stub(groupname_col="team")
    with pytest.raises(ValueError, match="summary_rows"):
        grouped.tab_stub()

    assert "**3**" in grouped.tab_stub(rowname_col="team", groupname_col="region").as_markdown()
    # Only B changes membership, and only A has a summary.
    assert "**3**" in grouped.tab_stub(groupname_col="split").as_markdown()
    grand = gt.grand_summary_rows(fns=sums)
    assert "**10**" in grand.tab_stub(groupname_col="team").as_markdown()
