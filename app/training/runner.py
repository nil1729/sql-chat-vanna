from app.vn import vn


def train():
    df_information_schema = vn.run_sql(
        "SELECT * FROM iceberg.information_schema.columns WHERE table_schema = 'vn0'"
    )
    plan = vn.get_training_plan_generic(df_information_schema)
    vn.train(plan=plan)

    df_tables = vn.run_sql(
        "SELECT * FROM iceberg.information_schema.tables WHERE table_schema = 'vn0'"
    )

    for _, row in df_tables.iterrows():
        fqn = row.table_schema + "." + row.table_name
        df_table_ddl = vn.run_sql(f"SHOW CREATE TABLE {fqn}")
        for _, ddl in df_table_ddl.iterrows():
            first_value = ddl.iloc[0]  # Get the first column value
            vn.train(ddl=first_value)

    print(vn.get_training_data())


if __name__ == "__main__":
    train()
