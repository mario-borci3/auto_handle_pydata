df.isna().sum()
pd.set_option('display.max_rows', None)
(df.isna().mean() * 100).sort_values(ascending=False)
def handle_missing_data(
    df,
    protected_cols,
    drop_threshold=0.5,
    flag_threshold=0.05
):

##   Automatically handle missing data in a df based on:
#    - percentage missing
#    - column data type (numeric vs categorical)
#WARNING: WILL DROP ALL DATA IN COLUMNS OVER SPECIFIED DROP THRESHOLD

#    Parameters:
#    df : pandas DataFrame
#        Input dataframe
#    drop_threshold : float
#        Drop columns with missing % >= this value
#    flag_threshold : float
#        Add missing flag if missing % >= this value

#    Returns:
#        New cleaned pandas df

    df = df.copy()
    #Allows for 0,1, or multiple protected columns
    if protected_cols is None:
        protected_cols = set()
    elif isinstance(protected_cols, str):    #Specifically makes sure all column names passed are interpretted correctly
        protected_cols = {protected_cols}
    else:
        protected_cols = set(protected_cols)
        
    for col in df.columns:
        missing_pct = df[col].isna().mean()
        # Ignores any protected columns
        if col in protected_cols:
            continue
        # Drops columns under drop threshold (should be 50%)
        if missing_pct >= drop_threshold:
            df.drop(columns=[col], inplace=True)
            continue #Skip straight to beginning of for loop
        # Adds missing flags if needed
        if missing_pct >= flag_threshold:
            df[f"{col}_missing"] = df[col].isna().astype(int)
        # Imputes numeric columns
        if pd.api.types.is_numeric_dtype(df[col]):
            if missing_pct > 0:
                median_value = df[col].median()
                df[col] = df[col].fillna(median_value)
        # Imputes categorical columns
        else:
            if missing_pct > 0:
                if missing_pct < 0.2:
                    mode_value = df[col].mode()
                    if not mode_value.empty:
                        df[col] = df[col].fillna(mode_value[0])
                else:
                    df[col] = df[col].fillna("Unknown")
    return df
ndf = handle_missing_data(df,['JobSat'])
ndf.isna().sum()