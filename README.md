Last updated: 2026-12-05

# مكتبة pydriller للغة APL

مكتبة pydriller للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydriller`.

## التثبيت

```
عمار مكتبة تحميل pydriller
```

أو من داخل مشروعك:

```apl
استورد pydriller
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydriller`، فلازم تكون متسطبة:

```
pip install PyDriller
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 69، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدريلير_جيت_جيت` | `pydriller.git.Git` | دالة |
| `بيدريلير_جيت_جيت_إجمالي_كوميتس` | `pydriller.git.Git.total_commits` | دالة |
| `بيدريلير_جيت_جيت_امسح` | `pydriller.git.Git.clear` | دالة |
| `بيدريلير_جيت_جيت_تشيكاوت` | `pydriller.git.Git.checkout` | دالة |
| `بيدريلير_جيت_جيت_جلب_تاجيد_كوميتس` | `pydriller.git.Git.get_tagged_commits` | دالة |
| `بيدريلير_جيت_جيت_جلب_رأس` | `pydriller.git.Git.get_head` | دالة |
| `بيدريلير_جيت_جيت_جلب_قائمة_كوميتس` | `pydriller.git.Git.get_list_commits` | دالة |
| `بيدريلير_جيت_جيت_جلب_كوميت` | `pydriller.git.Git.get_commit` | دالة |
| `بيدريلير_جيت_جيت_جلب_كوميت_فروم_تاج` | `pydriller.git.Git.get_commit_from_tag` | دالة |
| `بيدريلير_جيت_جيت_جلب_كوميت_فروم_جيتبيثون` | `pydriller.git.Git.get_commit_from_gitpython` | دالة |
| `بيدريلير_جيت_جيت_جلب_كوميتس_آخر_موديفيد_أسطر` | `pydriller.git.Git.get_commits_last_modified_lines` | دالة |
| `بيدريلير_جيت_جيت_جلب_كوميتس_موديفيد_ملف` | `pydriller.git.Git.get_commits_modified_file` | دالة |
| `بيدريلير_جيت_جيت_ديف` | `pydriller.git.Git.diff` | دالة |
| `بيدريلير_جيت_جيت_ريسيت` | `pydriller.git.Git.reset` | دالة |
| `بيدريلير_جيت_جيت_فيليس` | `pydriller.git.Git.files` | دالة |
| `بيدريلير_دومين_ديفيلوبير_ديفيلوبير` | `pydriller.domain.developer.Developer` | دالة |
| `بيدريلير_دومين_كوميت_DMM_بروبيرتي` | `pydriller.domain.commit.DMMProperty` | دالة |
| `بيدريلير_دومين_كوميت_كوميت` | `pydriller.domain.commit.Commit` | دالة |
| `بيدريلير_دومين_كوميت_موديفيد_ملف` | `pydriller.domain.commit.ModifiedFile` | دالة |
| `بيدريلير_دومين_كوميت_موديفيكاتيون_نوع` | `pydriller.domain.commit.ModificationType` | دالة |
| `بيدريلير_دومين_كوميت_ميثود` | `pydriller.domain.commit.Method` | دالة |
| `بيدريلير_دومين_كوميت_ميثود_هل_لو_ريسك` | `pydriller.domain.commit.Method.is_low_risk` | دالة |
| `بيدريلير_ريبوسيتوري_ريبوسيتوري` | `pydriller.repository.Repository` | دالة |
| `بيدريلير_ريبوسيتوري_ريبوسيتوري_ترافيرس_كوميتس` | `pydriller.repository.Repository.traverse_commits` | دالة |
| `بيدريلير_ريبوسيتوري_مالفورميد_ورل` | `pydriller.repository.MalformedUrl` | دالة |
| `بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد` | `pydriller.metrics.process.lines_count.LinesCount` | دالة |
| `بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_أقصى_اديد` | `pydriller.metrics.process.lines_count.LinesCount.max_added` | دالة |
| `بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_أقصى_ريموفيد` | `pydriller.metrics.process.lines_count.LinesCount.max_removed` | دالة |
| `بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_افج_اديد` | `pydriller.metrics.process.lines_count.LinesCount.avg_added` | دالة |
| `بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_افج_ريموفيد` | `pydriller.metrics.process.lines_count.LinesCount.avg_removed` | دالة |
| `بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_عدد` | `pydriller.metrics.process.lines_count.LinesCount.count` | دالة |
| `بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_عدد_اديد` | `pydriller.metrics.process.lines_count.LinesCount.count_added` | دالة |
| `بيدريلير_ميتريكس_بروسيس_أسطر_عدد_أسطر_عدد_عدد_ريموفيد` | `pydriller.metrics.process.lines_count.LinesCount.count_removed` | دالة |
| `بيدريلير_ميتريكس_بروسيس_بروسيس_متري_بروسيس_متري` | `pydriller.metrics.process.process_metric.ProcessMetric` | دالة |
| `بيدريلير_ميتريكس_بروسيس_بروسيس_متري_بروسيس_متري_عدد` | `pydriller.metrics.process.process_metric.ProcessMetric.count` | دالة |
| `بيدريلير_ميتريكس_بروسيس_تشانج_ضبط_تشانج_ضبط` | `pydriller.metrics.process.change_set.ChangeSet` | دالة |
| `بيدريلير_ميتريكس_بروسيس_تشانج_ضبط_تشانج_ضبط_أقصى` | `pydriller.metrics.process.change_set.ChangeSet.max` | دالة |
| `بيدريلير_ميتريكس_بروسيس_تشانج_ضبط_تشانج_ضبط_افج` | `pydriller.metrics.process.change_set.ChangeSet.avg` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن` | `pydriller.metrics.process.code_churn.CodeChurn` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن_أقصى` | `pydriller.metrics.process.code_churn.CodeChurn.max` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن_افج` | `pydriller.metrics.process.code_churn.CodeChurn.avg` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن_جلب_اديد_اند_ريموفيد_أسطر` | `pydriller.metrics.process.code_churn.CodeChurn.get_added_and_removed_lines` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كود_تشورن_كود_تشورن_عدد` | `pydriller.metrics.process.code_churn.CodeChurn.count` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كوميتس_عدد_كوميتس_عدد` | `pydriller.metrics.process.commits_count.CommitsCount` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كوميتس_عدد_كوميتس_عدد_عدد` | `pydriller.metrics.process.commits_count.CommitsCount.count` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_عدد_كونتريبوتورس_عدد` | `pydriller.metrics.process.contributors_count.ContributorsCount` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_عدد_كونتريبوتورس_عدد_عدد` | `pydriller.metrics.process.contributors_count.ContributorsCount.count` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_عدد_كونتريبوتورس_عدد_عدد_مينور` | `pydriller.metrics.process.contributors_count.ContributorsCount.count_minor` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_يكسبيرينك_كونتريبوتورس_يكسبيرينك` | `pydriller.metrics.process.contributors_experience.ContributorsExperience` | دالة |
| `بيدريلير_ميتريكس_بروسيس_كونتريبوتورس_يكسبيرينك_كونتريبوتورس_يكسبيرينك_عدد` | `pydriller.metrics.process.contributors_experience.ContributorsExperience.count` | دالة |
| `بيدريلير_ميتريكس_بروسيس_هونكس_عدد_هونكس_عدد` | `pydriller.metrics.process.hunks_count.HunksCount` | دالة |
| `بيدريلير_ميتريكس_بروسيس_هونكس_عدد_هونكس_عدد_عدد` | `pydriller.metrics.process.hunks_count.HunksCount.count` | دالة |
| `بيدريلير_ميتريكس_بروسيس_هيستوري_كومبليكسيتي_هيستوري_كومبليكسيتي` | `pydriller.metrics.process.history_complexity.HistoryComplexity` | دالة |
| `بيدريلير_ميتريكس_بروسيس_هيستوري_كومبليكسيتي_هيستوري_كومبليكسيتي_عدد` | `pydriller.metrics.process.history_complexity.HistoryComplexity.count` | دالة |
| `بيدريلير_وتيلس_كونف_كونف` | `pydriller.utils.conf.Conf` | دالة |
| `بيدريلير_وتيلس_كونف_كونف_بويلد_ارجس` | `pydriller.utils.conf.Conf.build_args` | دالة |
| `بيدريلير_وتيلس_كونف_كونف_جلب` | `pydriller.utils.conf.Conf.get` | دالة |
| `بيدريلير_وتيلس_كونف_كونف_جلب_ستارتينج_كوميت` | `pydriller.utils.conf.Conf.get_starting_commit` | دالة |
| `بيدريلير_وتيلس_كونف_كونف_جلب_يندينج_كوميت` | `pydriller.utils.conf.Conf.get_ending_commit` | دالة |
| `بيدريلير_وتيلس_كونف_كونف_سانيتي_تشيك_فيلتيرس` | `pydriller.utils.conf.Conf.sanity_check_filters` | دالة |
| `بيدريلير_وتيلس_كونف_كونف_ضبط_قيمة` | `pydriller.utils.conf.Conf.set_value` | دالة |
| `بيدريلير_وتيلس_كونف_كونف_فقط_واحد_صفّي` | `pydriller.utils.conf.Conf.only_one_filter` | دالة |
| `بيدريلير_وتيلس_كونف_كونف_هل_كوميت_فيلتيريد` | `pydriller.utils.conf.Conf.is_commit_filtered` | دالة |
| `بيدريلير_وتيلس_ميلماب_افتراضي_ديفيلوبير_فاكتوري` | `pydriller.utils.mailmap.DefaultDeveloperFactory` | دالة |
| `بيدريلير_وتيلس_ميلماب_افتراضي_ديفيلوبير_فاكتوري_جلب_ديفيلوبير` | `pydriller.utils.mailmap.DefaultDeveloperFactory.get_developer` | دالة |
| `بيدريلير_وتيلس_ميلماب_ديفيلوبير_فاكتوري` | `pydriller.utils.mailmap.DeveloperFactory` | دالة |
| `بيدريلير_وتيلس_ميلماب_ديفيلوبير_فاكتوري_جلب_ديفيلوبير` | `pydriller.utils.mailmap.DeveloperFactory.get_developer` | دالة |
| `بيدريلير_وتيلس_ميلماب_ميلماب_ديفيلوبير_فاكتوري` | `pydriller.utils.mailmap.MailmapDeveloperFactory` | دالة |
| `بيدريلير_وتيلس_ميلماب_ميلماب_ديفيلوبير_فاكتوري_جلب_ديفيلوبير` | `pydriller.utils.mailmap.MailmapDeveloperFactory.get_developer` | دالة |
| `بيدريلير_دومين_كوميت_ميثود_UNIT_SIZE_LOW_RISK_ثريشولد` | `pydriller.domain.commit.Method.UNIT_SIZE_LOW_RISK_THRESHOLD` | ثابت |
| `بيدريلير_دومين_كوميت_ميثود_UNIT_كومبليكسيتي_LOW_RISK_ثريشولد` | `pydriller.domain.commit.Method.UNIT_COMPLEXITY_LOW_RISK_THRESHOLD` | ثابت |
| `بيدريلير_دومين_كوميت_ميثود_UNIT_ينتيرفاسينج_LOW_RISK_ثريشولد` | `pydriller.domain.commit.Method.UNIT_INTERFACING_LOW_RISK_THRESHOLD` | ثابت |
