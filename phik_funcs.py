"""مولّد تلقائياً — مكتبة phik لـ APL.

مكتبة phik للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية phik، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHIK_FUNCS = {
    "فيك_إحصاءات_ثيوريتيكال_ندوف": "phik.statistics.theoretical_ndof",
    "فيك_إحصاءات_جلب_بيرسون_تشي_سكوار": "phik.statistics.get_pearson_chi_square",
    "فيك_إحصاءات_جلب_تشي_2_وسينج_ديبيندينت_فريكوينسي_يستيماتيس": "phik.statistics.get_chi2_using_dependent_frequency_estimates",
    "فيك_إحصاءات_جلب_ديبيندينت_فريكوينسي_يستيماتيس": "phik.statistics.get_dependent_frequency_estimates",
    "فيك_إحصاءات_ز_فروم_لوجب": "phik.statistics.z_from_logp",
    "فيك_إحصاءات_يستيمات_سيمبل_ندوف": "phik.statistics.estimate_simple_ndof",
    "فيك_إحصاءات_يستيمات_ندوف": "phik.statistics.estimate_ndof",
    "فيك_اوتليرس_اوتلير_سيجنيفيكانك_فروم_اري": "phik.outliers.outlier_significance_from_array",
    "فيك_اوتليرس_اوتلير_سيجنيفيكانك_فروم_بينيد_اري": "phik.outliers.outlier_significance_from_binned_array",
    "فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريسيس": "phik.outliers.outlier_significance_matrices",
    "فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريسيس_فروم_ريبينيد_دف": "phik.outliers.outlier_significance_matrices_from_rebinned_df",
    "فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريكس": "phik.outliers.outlier_significance_matrix",
    "فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريكس_فروم_ريبينيد_دف": "phik.outliers.outlier_significance_matrix_from_rebinned_df",
    "فيك_اوتليرس_اوتلير_سيجنيفيكانك_ماتريكس_فروم_هيست_2_د": "phik.outliers.outlier_significance_matrix_from_hist2d",
    "فيك_اوتليرس_بويسون_وبس_ب": "phik.outliers.poisson_obs_p",
    "فيك_اوتليرس_بويسون_وبس_ز": "phik.outliers.poisson_obs_z",
    "فيك_اوتليرس_بويسون_وبس_ميد_ب": "phik.outliers.poisson_obs_mid_p",
    "فيك_اوتليرس_بويسون_وبس_ميد_ز": "phik.outliers.poisson_obs_mid_z",
    "فيك_اوتليرس_جلب_اوتلير_سيجنيفيكانسيس": "phik.outliers.get_outlier_significances",
    "فيك_اوتليرس_جلب_بويسون_ونسيرتينتي": "phik.outliers.get_poisson_uncertainty",
    "فيك_اوتليرس_جلب_ونسيرتينتي": "phik.outliers.get_uncertainty",
    "فيك_اوتليرس_جلب_يكساكت_بويسون_ونسيرتينتي": "phik.outliers.get_exact_poisson_uncertainty",
    "فيك_اوتليرس_جلب_ينديبيندينت_فريكوينسي_يستيماتيس": "phik.outliers.get_independent_frequency_estimates",
    "فيك_اوتليرس_سجل_بويسون_وبس_ب": "phik.outliers.log_poisson_obs_p",
    "فيك_اوتليرس_سجل_بويسون_وبس_ميد_ب": "phik.outliers.log_poisson_obs_mid_p",
    "فيك_بيانات_كواليتي_دق_تشيك_نونيكوي_قيم": "phik.data_quality.dq_check_nunique_values",
    "فيك_بيانات_كواليتي_دق_تشيك_هيست_2_د": "phik.data_quality.dq_check_hist2d",
    "فيك_بيتينك_سجل_ينكومبيتا": "phik.betainc.log_incompbeta",
    "فيك_بيتينك_كونتفراكتبيتا": "phik.betainc.contfractbeta",
    "فيك_بيتينك_ينكومبيتا": "phik.betainc.incompbeta",
    "فيك_بيفاريات_بيفاريات_نورمال_ثيوري": "phik.bivariate.bivariate_normal_theory",
    "فيك_بيفاريات_تشي_2_فروم_فيك": "phik.bivariate.chi2_from_phik",
    "فيك_بيفاريات_فيك_فروم_تشي_2": "phik.bivariate.phik_from_chi2",
    "فيك_بينينج_إنشاء_كوريلاتيون_وفيرفيو_تابل": "phik.binning.create_correlation_overview_table",
    "فيك_بينينج_اوتو_بين_بيانات": "phik.binning.auto_bin_data",
    "فيك_بينينج_بين_اري": "phik.binning.bin_array",
    "فيك_بينينج_بين_بيانات": "phik.binning.bin_data",
    "فيك_بينينج_بين_يدجيس": "phik.binning.bin_edges",
    "فيك_بينينج_هيست_2_د": "phik.binning.hist2d",
    "فيك_بينينج_هيست_2_د_فروم_اري": "phik.binning.hist2d_from_array",
    "فيك_بينينج_هيست_2_د_فروم_ريبينيد_دف": "phik.binning.hist2d_from_rebinned_df",
    "فيك_ريبورت_بلوت_كوريلاتيون_ماتريكس": "phik.report.plot_correlation_matrix",
    "فيك_ريبورت_بلوت_هيست_اند_فونك": "phik.report.plot_hist_and_func",
    "فيك_ريبورت_كوريلاتيون_ريبورت": "phik.report.correlation_report",
    "فيك_ريساورسيس_فيكستور": "phik.resources.fixture",
    "فيك_ريساورسيس_نوتيبوك": "phik.resources.notebook",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_اري": "phik.significance.significance_from_array",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_بينيد_اري": "phik.significance.significance_from_binned_array",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_تشي_2_MC": "phik.significance.significance_from_chi2_MC",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_تشي_2_اسيمبتوتيك": "phik.significance.significance_from_chi2_asymptotic",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_تشي_2_ندوف": "phik.significance.significance_from_chi2_ndof",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_تشي_2_هيبريد": "phik.significance.significance_from_chi2_hybrid",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_ريبينيد_دف": "phik.significance.significance_from_rebinned_df",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_فروم_هيست_2_د": "phik.significance.significance_from_hist2d",
    "فيك_سيجنيفيكانك_سيجنيفيكانك_ماتريكس": "phik.significance.significance_matrix",
    "فيك_سيجنيفيكانك_فيت_تيست_ستاتيستيك_ديستريبوتيون": "phik.significance.fit_test_statistic_distribution",
    "فيك_سيجنيفيكانك_هفونك": "phik.significance.hfunc",
    "فيك_سيمولاتيون_سيم_2_د_بيانات": "phik.simulation.sim_2d_data",
    "فيك_سيمولاتيون_سيم_2_د_بيانات_باتيفيلد": "phik.simulation.sim_2d_data_patefield",
    "فيك_سيمولاتيون_سيم_2_د_ضرب_مولتينومينال": "phik.simulation.sim_2d_product_multinominal",
    "فيك_سيمولاتيون_سيم_بيانات": "phik.simulation.sim_data",
    "فيك_سيمولاتيون_سيم_تشي_2_ديستريبوتيون": "phik.simulation.sim_chi2_distribution",
    "فيك_فيك_جلوبال_فيك_اري": "phik.phik.global_phik_array",
    "فيك_فيك_جلوبال_فيك_فروم_ريبينيد_دف": "phik.phik.global_phik_from_rebinned_df",
    "فيك_فيك_سبارك_فيك_ماتريكس_فروم_هيست_2_د_قاموس": "phik.phik.spark_phik_matrix_from_hist2d_dict",
    "فيك_فيك_فيك_فروم_اري": "phik.phik.phik_from_array",
    "فيك_فيك_فيك_فروم_بينيد_اري": "phik.phik.phik_from_binned_array",
    "فيك_فيك_فيك_فروم_ريبينيد_دف": "phik.phik.phik_from_rebinned_df",
    "فيك_فيك_فيك_فروم_هيست_2_د": "phik.phik.phik_from_hist2d",
    "فيك_فيك_فيك_ماتريكس": "phik.phik.phik_matrix",
    "فيك_فيك_فيك_وبسيرفيد_فس_يكسبيكتيد_فروم_ريبينيد_دف": "phik.phik.phik_observed_vs_expected_from_rebinned_df",
    "فيك_وتيلس_اري_ليك_إلى_داتافرام": "phik.utils.array_like_to_dataframe",
    "فيك_وتيلس_جويس_ينتيرفال_كولس": "phik.utils.guess_interval_cols",
    "فيك_وتيلس_ماك_شابيس_يكوال": "phik.utils.make_shapes_equal",
    "فيك_ينتري_بوينتس_فيك_تريال": "phik.entry_points.phik_trial",
}

PHIK_CONSTS = {
    "فيك_بيفاريات_USE_QMVN": "phik.bivariate.USE_QMVN",
    "فيك_ديفينيتيونس_OF": "phik.definitions.OF",
    "فيك_ديفينيتيونس_UF": "phik.definitions.UF",
    "فيك_سيمكور_CPP_سوبورت": "phik.simcore.CPP_SUPPORT",
    "فيك_سيمولاتيون_CPP_سوبورت": "phik.simulation.CPP_SUPPORT",
    "فيك_سيمولاتيون_NUMPY_INT_MAX": "phik.simulation.NUMPY_INT_MAX",
}

IMPORT_MODULES = ['phik', 'phik.betainc', 'phik.binning', 'phik.bivariate', 'phik.data_quality', 'phik.definitions', 'phik.entry_points', 'phik.outliers', 'phik.phik', 'phik.report', 'phik.resources', 'phik.significance', 'phik.simcore', 'phik.simulation', 'phik.statistics', 'phik.utils']
IMPORT_CHECK = r"(?<![\w.])(?:phik)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHIK_HELP = [
    "# phik - مكتبة phik للغة APL",
]

_PHIK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _phik_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHIK_CONSTS:
        return PHIK_CONSTS[word]
    if word in PHIK_FUNCS:
        return PHIK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHIK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHIK_TOKEN.sub(_phik_replace, text)
