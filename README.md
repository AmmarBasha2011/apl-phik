Last updated: 2026-12-04

# مكتبة phik للغة APL

مكتبة phik للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `phik`.

## التثبيت

```
عمار مكتبة تحميل phik
```

أو من داخل مشروعك:

```apl
استورد phik
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `phik`، فلازم تكون متسطبة:

```
pip install phik
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 75، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيك_إحصاءات_ثيوريتيكال_ندوف` | `phik.statistics.theoretical_ndof` | دالة |
| `فيك_إحصاءات_جلب_بيرسون_تشي_سكوار` | `phik.statistics.get_pearson_chi_square` | دالة |
| `فيك_إحصاءات_جلب_تشي_2_وسينج_ديبيندينت_فريكوينسي_يستيماتيس` | `phik.statistics.get_chi2_using_dependent_frequency_estimates` | دالة |
| `فيك_إحصاءات_جلب_ديبيندينت_فريكوينسي_يستيماتيس` | `phik.statistics.get_dependent_frequency_estimates` | دالة |
| `فيك_إحصاءات_ز_فروم_لوجب` | `phik.statistics.z_from_logp` | دالة |
| `فيك_إحصاءات_يستيمات_سيمبل_ندوف` | `phik.statistics.estimate_simple_ndof` | دالة |
| `فيك_إحصاءات_يستيمات_ندوف` | `phik.statistics.estimate_ndof` | دالة |
| `فيك_اوتليرس_اوتلير_سيجنيفيكانك_فروم_اري` | `phik.outliers.outlier_significance_from_array` | دالة |
| `فيك_اوتليرس_اوتلير_سيجنيفيكانك_فروم_بينيد_اري` | `phik.outliers.outlier_significance_from_binned_array` | دالة |
| `فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريسيس` | `phik.outliers.outlier_significance_matrices` | دالة |
| `فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريسيس_فروم_ريبينيد_دف` | `phik.outliers.outlier_significance_matrices_from_rebinned_df` | دالة |
| `فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريكس` | `phik.outliers.outlier_significance_matrix` | دالة |
| `فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريكس_فروم_ريبينيد_دف` | `phik.outliers.outlier_significance_matrix_from_rebinned_df` | دالة |
| `فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريكس_فروم_هيست_2_د` | `phik.outliers.outlier_significance_matrix_from_hist2d` | دالة |
| `فيك_اوتليرس_بويسون_وبس_ب` | `phik.outliers.poisson_obs_p` | دالة |
| `فيك_اوتليرس_بويسون_وبس_ز` | `phik.outliers.poisson_obs_z` | دالة |
| `فيك_اوتليرس_بويسون_وبس_ميد_ب` | `phik.outliers.poisson_obs_mid_p` | دالة |
| `فيك_اوتليرس_بويسون_وبس_ميد_ز` | `phik.outliers.poisson_obs_mid_z` | دالة |
| `فيك_اوتليرس_جلب_اوتلير_سيجنيفيكانسيس` | `phik.outliers.get_outlier_significances` | دالة |
| `فيك_اوتليرس_جلب_بويسون_ونسيرتينتي` | `phik.outliers.get_poisson_uncertainty` | دالة |
| `فيك_اوتليرس_جلب_ونسيرتينتي` | `phik.outliers.get_uncertainty` | دالة |
| `فيك_اوتليرس_جلب_يكساكت_بويسون_ونسيرتينتي` | `phik.outliers.get_exact_poisson_uncertainty` | دالة |
| `فيك_اوتليرس_جلب_ينديبيندينت_فريكوينسي_يستيماتيس` | `phik.outliers.get_independent_frequency_estimates` | دالة |
| `فيك_اوتليرس_سجل_بويسون_وبس_ب` | `phik.outliers.log_poisson_obs_p` | دالة |
| `فيك_اوتليرس_سجل_بويسون_وبس_ميد_ب` | `phik.outliers.log_poisson_obs_mid_p` | دالة |
| `فيك_بيانات_كواليتي_دق_تشيك_نونيكوي_قيم` | `phik.data_quality.dq_check_nunique_values` | دالة |
| `فيك_بيانات_كواليتي_دق_تشيك_هيست_2_د` | `phik.data_quality.dq_check_hist2d` | دالة |
| `فيك_بيتينك_سجل_ينكومبيتا` | `phik.betainc.log_incompbeta` | دالة |
| `فيك_بيتينك_كونتفراكتبيتا` | `phik.betainc.contfractbeta` | دالة |
| `فيك_بيتينك_ينكومبيتا` | `phik.betainc.incompbeta` | دالة |
| `فيك_بيفاريات_بيفاريات_نورمال_ثيوري` | `phik.bivariate.bivariate_normal_theory` | دالة |
| `فيك_بيفاريات_تشي_2_فروم_فيك` | `phik.bivariate.chi2_from_phik` | دالة |
| `فيك_بيفاريات_فيك_فروم_تشي_2` | `phik.bivariate.phik_from_chi2` | دالة |
| `فيك_بينينج_إنشاء_كوريلاتيون_وفيرفيو_تابل` | `phik.binning.create_correlation_overview_table` | دالة |
| `فيك_بينينج_اوتو_بين_بيانات` | `phik.binning.auto_bin_data` | دالة |
| `فيك_بينينج_بين_اري` | `phik.binning.bin_array` | دالة |
| `فيك_بينينج_بين_بيانات` | `phik.binning.bin_data` | دالة |
| `فيك_بينينج_بين_يدجيس` | `phik.binning.bin_edges` | دالة |
| `فيك_بينينج_هيست_2_د` | `phik.binning.hist2d` | دالة |
| `فيك_بينينج_هيست_2_د_فروم_اري` | `phik.binning.hist2d_from_array` | دالة |
| `فيك_بينينج_هيست_2_د_فروم_ريبينيد_دف` | `phik.binning.hist2d_from_rebinned_df` | دالة |
| `فيك_ريبورت_بلوت_كوريلاتيون_ماتريكس` | `phik.report.plot_correlation_matrix` | دالة |
| `فيك_ريبورت_بلوت_هيست_اند_فونك` | `phik.report.plot_hist_and_func` | دالة |
| `فيك_ريبورت_كوريلاتيون_ريبورت` | `phik.report.correlation_report` | دالة |
| `فيك_ريساورسيس_فيكستور` | `phik.resources.fixture` | دالة |
| `فيك_ريساورسيس_نوتيبوك` | `phik.resources.notebook` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_اري` | `phik.significance.significance_from_array` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_بينيد_اري` | `phik.significance.significance_from_binned_array` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_تشي_2_MC` | `phik.significance.significance_from_chi2_MC` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_تشي_2_اسيمبتوتيك` | `phik.significance.significance_from_chi2_asymptotic` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_تشي_2_ندوف` | `phik.significance.significance_from_chi2_ndof` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_تشي_2_هيبريد` | `phik.significance.significance_from_chi2_hybrid` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_ريبينيد_دف` | `phik.significance.significance_from_rebinned_df` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_هيست_2_د` | `phik.significance.significance_from_hist2d` | دالة |
| `فيك_سيجنيفيكانك_سيجنيفيكانك_ماتريكس` | `phik.significance.significance_matrix` | دالة |
| `فيك_سيجنيفيكانك_فيت_تيست_ستاتيستيك_ديستريبوتيون` | `phik.significance.fit_test_statistic_distribution` | دالة |
| `فيك_سيجنيفيكانك_هفونك` | `phik.significance.hfunc` | دالة |
| `فيك_سيمولاتيون_سيم_2_د_بيانات` | `phik.simulation.sim_2d_data` | دالة |
| `فيك_سيمولاتيون_سيم_2_د_بيانات_باتيفيلد` | `phik.simulation.sim_2d_data_patefield` | دالة |
| `فيك_سيمولاتيون_سيم_2_د_ضرب_مولتينومينال` | `phik.simulation.sim_2d_product_multinominal` | دالة |
| `فيك_سيمولاتيون_سيم_بيانات` | `phik.simulation.sim_data` | دالة |
| `فيك_سيمولاتيون_سيم_تشي_2_ديستريبوتيون` | `phik.simulation.sim_chi2_distribution` | دالة |
| `فيك_فيك_جلوبال_فيك_اري` | `phik.phik.global_phik_array` | دالة |
| `فيك_فيك_جلوبال_فيك_فروم_ريبينيد_دف` | `phik.phik.global_phik_from_rebinned_df` | دالة |
| `فيك_فيك_سبارك_فيك_ماتريكس_فروم_هيست_2_د_قاموس` | `phik.phik.spark_phik_matrix_from_hist2d_dict` | دالة |
| `فيك_فيك_فيك_فروم_اري` | `phik.phik.phik_from_array` | دالة |
| `فيك_فيك_فيك_فروم_بينيد_اري` | `phik.phik.phik_from_binned_array` | دالة |
| `فيك_فيك_فيك_فروم_ريبينيد_دف` | `phik.phik.phik_from_rebinned_df` | دالة |
| `فيك_فيك_فيك_فروم_هيست_2_د` | `phik.phik.phik_from_hist2d` | دالة |
| `فيك_فيك_فيك_ماتريكس` | `phik.phik.phik_matrix` | دالة |
| `فيك_فيك_فيك_وبسيرفيد_فس_يكسبيكتيد_فروم_ريبينيد_دف` | `phik.phik.phik_observed_vs_expected_from_rebinned_df` | دالة |
| `فيك_وتيلس_اري_ليك_إلى_داتافرام` | `phik.utils.array_like_to_dataframe` | دالة |
| `فيك_وتيلس_جويس_ينتيرفال_كولس` | `phik.utils.guess_interval_cols` | دالة |
| `فيك_وتيلس_ماك_شابيس_يكوال` | `phik.utils.make_shapes_equal` | دالة |
| `فيك_ينتري_بوينتس_فيك_تريال` | `phik.entry_points.phik_trial` | دالة |
| `فيك_بيفاريات_USE_QMVN` | `phik.bivariate.USE_QMVN` | ثابت |
| `فيك_ديفينيتيونس_OF` | `phik.definitions.OF` | ثابت |
| `فيك_ديفينيتيونس_UF` | `phik.definitions.UF` | ثابت |
| `فيك_سيمكور_CPP_سوبورت` | `phik.simcore.CPP_SUPPORT` | ثابت |
| `فيك_سيمولاتيون_CPP_سوبورت` | `phik.simulation.CPP_SUPPORT` | ثابت |
| `فيك_سيمولاتيون_NUMPY_INT_MAX` | `phik.simulation.NUMPY_INT_MAX` | ثابت |
