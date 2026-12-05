"""مولّد تلقائياً — مكتبة pydriller لـ APL.

مكتبة pydriller للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydriller، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDRILLER_FUNCS = {
    "بيدريلير_جيت_جيت": "pydriller.git.Git",
    "بيدريلير_جيت_جيت_إجمالي_كوميتس": "pydriller.git.Git.total_commits",
    "بيدريلير_جيت_جيت_امسح": "pydriller.git.Git.clear",
    "بيدريلير_جيت_جيت_تشيكاوت": "pydriller.git.Git.checkout",
    "بيدريلير_جيت_جيت_جلب_تاجيد_كوميتس": "pydriller.git.Git.get_tagged_commits",
    "بيدريلير_جيت_جيت_جلب_رأس": "pydriller.git.Git.get_head",
    "بيدريلير_جيت_جيت_جلب_قائمة_كوميتس": "pydriller.git.Git.get_list_commits",
    "بيدريلير_جيت_جيت_جلب_كوميت": "pydriller.git.Git.get_commit",
    "بيدريلير_جيت_جيت_جلب_كوميت_فروم_تاج": "pydriller.git.Git.get_commit_from_tag",
    "بيدريلير_جيت_جيت_جلب_كوميت_فروم_جيتبيثون": "pydriller.git.Git.get_commit_from_gitpython",
    "بيدريلير_جيت_جيت_جلب_كوميتس_آخر_موديفيد_أسطر": "pydriller.git.Git.get_commits_last_modified_lines",
    "بيدريلير_جيت_جيت_جلب_كوميتس_موديفيد_ملف": "pydriller.git.Git.get_commits_modified_file",
    "بيدريلير_جيت_جيت_ديف": "pydriller.git.Git.diff",
    "بيدريلير_جيت_جيت_ريسيت": "pydriller.git.Git.reset",
    "بيدريلير_جيت_جيت_فيليس": "pydriller.git.Git.files",
    "بيدريلير_دومين_ديفيلوبير_ديفيلوبير": "pydriller.domain.developer.Developer",
    "بيدريلير_دومين_كوميت_DMM_بروبيرتي": "pydriller.domain.commit.DMMProperty",
    "بيدريلير_دومين_كوميت_كوميت": "pydriller.domain.commit.Commit",
    "بيدريلير_دومين_كوميت_موديفيد_ملف": "pydriller.domain.commit.ModifiedFile",
    "بيدريلير_دومين_كوميت_موديفيكاتيون_نوع": "pydriller.domain.commit.ModificationType",
    "بيدريلير_دومين_كوميت_ميثود": "pydriller.domain.commit.Method",
    "بيدريلير_دومين_كوميت_ميثود_هل_لو_ريسك": "pydriller.domain.commit.Method.is_low_risk",
    "بيدريلير_ريبوسيتوري_ريبوسيتوري": "pydriller.repository.Repository",
    "بيدريلير_ريبوسيتوري_ريبوسيتوري_ترافيرس_كوميتس": "pydriller.repository.Repository.traverse_commits",
    "بيدريلير_ريبوسيتوري_مالفورميد_ورل": "pydriller.repository.MalformedUrl",
    "بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد": "pydriller.metrics.process.lines_count.LinesCount",
    "بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_أقصى_اديد": "pydriller.metrics.process.lines_count.LinesCount.max_added",
    "بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_أقصى_ريموفيد": "pydriller.metrics.process.lines_count.LinesCount.max_removed",
    "بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_افج_اديد": "pydriller.metrics.process.lines_count.LinesCount.avg_added",
    "بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_افج_ريموفيد": "pydriller.metrics.process.lines_count.LinesCount.avg_removed",
    "بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_عدد": "pydriller.metrics.process.lines_count.LinesCount.count",
    "بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_عدد_اديد": "pydriller.metrics.process.lines_count.LinesCount.count_added",
    "بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_عدد_ريموفيد": "pydriller.metrics.process.lines_count.LinesCount.count_removed",
    "بيدريلير_ميتريكس_بروسيس_بروسيس_متري_بروسيس_متري": "pydriller.metrics.process.process_metric.ProcessMetric",
    "بيدريلير_ميتريكس_بروسيس_بروسيس_متري_بروسيس_متري_عدد": "pydriller.metrics.process.process_metric.ProcessMetric.count",
    "بيدريلير_ميتريكس_بروسيس_تشانج_ضبط_تشانج_ضبط": "pydriller.metrics.process.change_set.ChangeSet",
    "بيدريلير_ميتريكس_بروسيس_تشانج_ضبط_تشانج_ضبط_أقصى": "pydriller.metrics.process.change_set.ChangeSet.max",
    "بيدريلير_ميتريكس_بروسيس_تشانج_ضبط_تشانج_ضبط_افج": "pydriller.metrics.process.change_set.ChangeSet.avg",
    "بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن": "pydriller.metrics.process.code_churn.CodeChurn",
    "بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن_أقصى": "pydriller.metrics.process.code_churn.CodeChurn.max",
    "بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن_افج": "pydriller.metrics.process.code_churn.CodeChurn.avg",
    "بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن_جلب_اديد_اند_ريموفيد_أسطر": "pydriller.metrics.process.code_churn.CodeChurn.get_added_and_removed_lines",
    "بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن_عدد": "pydriller.metrics.process.code_churn.CodeChurn.count",
    "بيدريلير_ميتريكس_بروسيس_كوميتس_عدد_كوميتس_عدد": "pydriller.metrics.process.commits_count.CommitsCount",
    "بيدريلير_ميتريكس_بروسيس_كوميتس_عدد_كوميتس_عدد_عدد": "pydriller.metrics.process.commits_count.CommitsCount.count",
    "بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_عدد_كونتريبوتورس_عدد": "pydriller.metrics.process.contributors_count.ContributorsCount",
    "بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_عدد_كونتريبوتورس_عدد_عدد": "pydriller.metrics.process.contributors_count.ContributorsCount.count",
    "بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_عدد_كونتريبوتورس_عدد_عدد_مينور": "pydriller.metrics.process.contributors_count.ContributorsCount.count_minor",
    "بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_يكسبيرينك_كونتريبوتورس_يكسبيرينك": "pydriller.metrics.process.contributors_experience.ContributorsExperience",
    "بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_يكسبيرينك_كونتريبوتورس_يكسبيرينك_عدد": "pydriller.metrics.process.contributors_experience.ContributorsExperience.count",
    "بيدريلير_ميتريكس_بروسيس_هونكس_عدد_هونكس_عدد": "pydriller.metrics.process.hunks_count.HunksCount",
    "بيدريلير_ميتريكس_بروسيس_هونكس_عدد_هونكس_عدد_عدد": "pydriller.metrics.process.hunks_count.HunksCount.count",
    "بيدريلير_ميتريكس_بروسيس_هيستوري_كومبليكسيتي_هيستوري_كومبليكسيتي": "pydriller.metrics.process.history_complexity.HistoryComplexity",
    "بيدريلير_ميتريكس_بروسيس_هيستوري_كومبليكسيتي_هيستوري_كومبليكسيتي_عدد": "pydriller.metrics.process.history_complexity.HistoryComplexity.count",
    "بيدريلير_وتيلس_كونف_كونف": "pydriller.utils.conf.Conf",
    "بيدريلير_وتيلس_كونف_كونف_بويلد_ارجس": "pydriller.utils.conf.Conf.build_args",
    "بيدريلير_وتيلس_كونف_كونف_جلب": "pydriller.utils.conf.Conf.get",
    "بيدريلير_وتيلس_كونف_كونف_جلب_ستارتينج_كوميت": "pydriller.utils.conf.Conf.get_starting_commit",
    "بيدريلير_وتيلس_كونف_كونف_جلب_يندينج_كوميت": "pydriller.utils.conf.Conf.get_ending_commit",
    "بيدريلير_وتيلس_كونف_كونف_سانيتي_تشيك_فيلتيرس": "pydriller.utils.conf.Conf.sanity_check_filters",
    "بيدريلير_وتيلس_كونف_كونف_ضبط_قيمة": "pydriller.utils.conf.Conf.set_value",
    "بيدريلير_وتيلس_كونف_كونف_فقط_واحد_صفّي": "pydriller.utils.conf.Conf.only_one_filter",
    "بيدريلير_وتيلس_كونف_كونف_هل_كوميت_فيلتيريد": "pydriller.utils.conf.Conf.is_commit_filtered",
    "بيدريلير_وتيلس_ميلماب_افتراضي_ديفيلوبير_فاكتوري": "pydriller.utils.mailmap.DefaultDeveloperFactory",
    "بيدريلير_وتيلس_ميلماب_افتراضي_ديفيلوبير_فاكتوري_جلب_ديفيلوبير": "pydriller.utils.mailmap.DefaultDeveloperFactory.get_developer",
    "بيدريلير_وتيلس_ميلماب_ديفيلوبير_فاكتوري": "pydriller.utils.mailmap.DeveloperFactory",
    "بيدريلير_وتيلس_ميلماب_ديفيلوبير_فاكتوري_جلب_ديفيلوبير": "pydriller.utils.mailmap.DeveloperFactory.get_developer",
    "بيدريلير_وتيلس_ميلماب_ميلماب_ديفيلوبير_فاكتوري": "pydriller.utils.mailmap.MailmapDeveloperFactory",
    "بيدريلير_وتيلس_ميلماب_ميلماب_ديفيلوبير_فاكتوري_جلب_ديفيلوبير": "pydriller.utils.mailmap.MailmapDeveloperFactory.get_developer",
}

PYDRILLER_CONSTS = {
    "بيدريلير_دومين_كوميت_ميثود_UNIT_SIZE_LOW_RISK_ثريشولد": "pydriller.domain.commit.Method.UNIT_SIZE_LOW_RISK_THRESHOLD",
    "بيدريلير_دومين_كوميت_ميثود_UNIT_كومبليكسيتي_LOW_RISK_ثريشولد": "pydriller.domain.commit.Method.UNIT_COMPLEXITY_LOW_RISK_THRESHOLD",
    "بيدريلير_دومين_كوميت_ميثود_UNIT_ينتيرفاسينج_LOW_RISK_ثريشولد": "pydriller.domain.commit.Method.UNIT_INTERFACING_LOW_RISK_THRESHOLD",
}

IMPORT_MODULES = ['pydriller', 'pydriller.domain.commit', 'pydriller.domain.developer', 'pydriller.git', 'pydriller.metrics.process.change_set', 'pydriller.metrics.process.code_churn', 'pydriller.metrics.process.commits_count', 'pydriller.metrics.process.contributors_count', 'pydriller.metrics.process.contributors_experience', 'pydriller.metrics.process.history_complexity', 'pydriller.metrics.process.hunks_count', 'pydriller.metrics.process.lines_count', 'pydriller.metrics.process.process_metric', 'pydriller.repository', 'pydriller.utils.conf', 'pydriller.utils.mailmap']
IMPORT_CHECK = r"(?<![\w.])(?:pydriller)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDRILLER_HELP = [
    "# pydriller - مكتبة pydriller للغة APL",
]

_PYDRILLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydriller_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDRILLER_CONSTS:
        return PYDRILLER_CONSTS[word]
    if word in PYDRILLER_FUNCS:
        return PYDRILLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDRILLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDRILLER_TOKEN.sub(_pydriller_replace, text)
