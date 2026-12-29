Last updated: 2026-12-08

# مكتبة analytic_continuation للغة APL

مكتبة analytic_continuation للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `analytic_continuation`.

## التثبيت

```
عمار مكتبة تحميل analytic_continuation
```

أو من داخل مشروعك:

```apl
استورد analytic_continuation
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `analytic_continuation`، فلازم تكون متسطبة:

```
pip install analytic-continuation
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 173، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اناليتيك_كونتينواتيون_أنواع_بوينت` | `analytic_continuation.types.Point` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_بوينت_إلى_قاموس` | `analytic_continuation.types.Point.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_بوينت_إلى_كومبليكس` | `analytic_continuation.types.Point.to_complex` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_بوينت_فروم_قاموس` | `analytic_continuation.types.Point.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_بوينت_فروم_كومبليكس` | `analytic_continuation.types.Point.from_complex` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين` | `analytic_continuation.types.Spline` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_إلى_قاموس` | `analytic_continuation.types.Spline.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_باراميتيرس` | `analytic_continuation.types.SplineParameters` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_باراميتيرس_إلى_قاموس` | `analytic_continuation.types.SplineParameters.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_باراميتيرس_فروم_قاموس` | `analytic_continuation.types.SplineParameters.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_فروم_قاموس` | `analytic_continuation.types.Spline.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت` | `analytic_continuation.types.SplineExport` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_إلى_جسون` | `analytic_continuation.types.SplineExport.to_json` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_إلى_قاموس` | `analytic_continuation.types.SplineExport.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_جلب_بوليلين` | `analytic_continuation.types.SplineExport.get_polyline` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_فروم_جسون` | `analytic_continuation.types.SplineExport.from_json` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_فروم_قاموس` | `analytic_continuation.types.SplineExport.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_كومبليكس` | `analytic_continuation.types.Complex` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_كومبليكس_إلى_قاموس` | `analytic_continuation.types.Complex.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_كومبليكس_إلى_كومبليكس` | `analytic_continuation.types.Complex.to_complex` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_كومبليكس_فروم_قاموس` | `analytic_continuation.types.Complex.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_كومبليكس_فروم_كومبليكس` | `analytic_continuation.types.Complex.from_complex` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_لاورينت_طبّق` | `analytic_continuation.types.LaurentMap` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_لاورينت_طبّق_إلى_قاموس` | `analytic_continuation.types.LaurentMap.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_أنواع_لاورينت_طبّق_فروم_قاموس` | `analytic_continuation.types.LaurentMap.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير` | `analytic_continuation.progress.ProgressTracker` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_بدء_ستاج` | `analytic_continuation.progress.ProgressTracker.start_stage` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_تزامن_بدء_ستاج` | `analytic_continuation.progress.ProgressTracker.sync_start_stage` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_تزامن_حدّث_ستاج` | `analytic_continuation.progress.ProgressTracker.sync_update_stage` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_تزامن_كومبليت_ستاج` | `analytic_continuation.progress.ProgressTracker.sync_complete_stage` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_جلب_حالة` | `analytic_continuation.progress.ProgressTracker.get_state` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_حدّث_ستاج` | `analytic_continuation.progress.ProgressTracker.update_stage` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_سكيب_ستاج` | `analytic_continuation.progress.ProgressTracker.skip_stage` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_سوبسكريب` | `analytic_continuation.progress.ProgressTracker.subscribe` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_كومبليت_ستاج` | `analytic_continuation.progress.ProgressTracker.complete_stage` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_ستاج_معلومات` | `analytic_continuation.progress.StageInfo` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_ستاج_معلومات_إلى_قاموس` | `analytic_continuation.progress.StageInfo.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_بروجريس_فورمات_كلي_بروجريس` | `analytic_continuation.progress.format_cli_progress` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_سيسيون` | `analytic_continuation.logging_config.PipelineSession` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_سيسيون_إلى_قاموس` | `analytic_continuation.logging_config.PipelineSession.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير` | `analytic_continuation.logging_config.PipelineLogger` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_بدء_تاسك` | `analytic_continuation.logging_config.PipelineLogger.start_task` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_بدء_سيسيون` | `analytic_continuation.logging_config.PipelineLogger.start_session` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_جد_ريسومابل_سيسيون` | `analytic_continuation.logging_config.PipelineLogger.find_resumable_session` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_جلب_سيسيون` | `analytic_continuation.logging_config.PipelineLogger.get_session` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_جلب_كورينت_بروجريس` | `analytic_continuation.logging_config.PipelineLogger.get_current_progress` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_جلب_مخزّن_كومبوتاتيون` | `analytic_continuation.logging_config.PipelineLogger.get_cached_computation` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_حدّث_تاسك` | `analytic_continuation.logging_config.PipelineLogger.update_task` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_حدّث_سيسيون_ستاج` | `analytic_continuation.logging_config.PipelineLogger.update_session_stage` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_خطأ` | `analytic_continuation.logging_config.PipelineLogger.error` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_ديبوج` | `analytic_continuation.logging_config.PipelineLogger.debug` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_ذاكرة_مؤقتة_كومبوتاتيون` | `analytic_continuation.logging_config.PipelineLogger.cache_computation` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_ريجيستير_بروجريس_رد_نداء` | `analytic_continuation.logging_config.PipelineLogger.register_progress_callback` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_قائمة_سيسيونس` | `analytic_continuation.logging_config.PipelineLogger.list_sessions` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_كومبليت_تاسك` | `analytic_continuation.logging_config.PipelineLogger.complete_task` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_كومبوت_ينبوت_هاش` | `analytic_continuation.logging_config.PipelineLogger.compute_input_hash` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_معلومات` | `analytic_continuation.logging_config.PipelineLogger.info` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_نهاية_سيسيون` | `analytic_continuation.logging_config.PipelineLogger.end_session` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_وارنينج` | `analytic_continuation.logging_config.PipelineLogger.warning` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_ونريجيستير_بروجريس_رد_نداء` | `analytic_continuation.logging_config.PipelineLogger.unregister_progress_callback` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_بروجريس` | `analytic_continuation.logging_config.TaskProgress` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_بروجريس_إلى_قاموس` | `analytic_continuation.logging_config.TaskProgress.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس` | `analytic_continuation.logging_config.TaskStatus` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_جلب_لوجير` | `analytic_continuation.logging_config.get_logger` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_ترانسفورم_بارامس` | `analytic_continuation.space_adapter.TransformParams` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_ترانسفورم_بارامس_إلى_قاموس` | `analytic_continuation.space_adapter.TransformParams.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_ترانسفورم_بارامس_فروم_عرض_باوندس` | `analytic_continuation.space_adapter.TransformParams.from_view_bounds` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_ترانسفورم_بارامس_فروم_قاموس` | `analytic_continuation.space_adapter.TransformParams.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير` | `analytic_continuation.space_adapter.SpaceAdapter` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_إلى_قاموس` | `analytic_continuation.space_adapter.SpaceAdapter.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_بان` | `analytic_continuation.space_adapter.SpaceAdapter.pan` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_بوينت_إلى_سكرين` | `analytic_continuation.space_adapter.SpaceAdapter.transform_point_to_screen` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_بوينت_إلى_لوجيكال` | `analytic_continuation.space_adapter.SpaceAdapter.transform_point_to_logical` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_بوينتس_إلى_سكرين` | `analytic_continuation.space_adapter.SpaceAdapter.transform_points_to_screen` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_بوينتس_إلى_لوجيكال` | `analytic_continuation.space_adapter.SpaceAdapter.transform_points_to_logical` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_سبلين_إلى_سكرين` | `analytic_continuation.space_adapter.SpaceAdapter.transform_spline_to_screen` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_سبلين_إلى_لوجيكال` | `analytic_continuation.space_adapter.SpaceAdapter.transform_spline_to_logical` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_سبلين_يكسبورت_إلى_لوجيكال` | `analytic_continuation.space_adapter.SpaceAdapter.transform_spline_export_to_logical` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_زوم` | `analytic_continuation.space_adapter.SpaceAdapter.zoom` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_سكرين_إلى_كومبليكس` | `analytic_continuation.space_adapter.SpaceAdapter.screen_to_complex` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_سكرين_إلى_لوجيكال` | `analytic_continuation.space_adapter.SpaceAdapter.screen_to_logical` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_سكرين_ديستانك_إلى_لوجيكال` | `analytic_continuation.space_adapter.SpaceAdapter.screen_distance_to_logical` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_فروم_قاموس` | `analytic_continuation.space_adapter.SpaceAdapter.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_كومبليكس_إلى_سكرين` | `analytic_continuation.space_adapter.SpaceAdapter.complex_to_screen` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_لوجيكال_إلى_سكرين` | `analytic_continuation.space_adapter.SpaceAdapter.logical_to_screen` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_لوجيكال_ديستانك_إلى_سكرين` | `analytic_continuation.space_adapter.SpaceAdapter.logical_distance_to_screen` | دالة |
| `اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ويث_بارامس` | `analytic_continuation.space_adapter.SpaceAdapter.with_params` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_جلب_إعداد` | `analytic_continuation.schemas.get_config` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_جلب_ستشيما` | `analytic_continuation.schemas.get_schema` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_جلب_يكسامبل` | `analytic_continuation.schemas.get_example` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_ستشيما_نوت_فاوند_خطأ` | `analytic_continuation.schemas.SchemaNotFoundError` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_فاليدات` | `analytic_continuation.schemas.validate` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_فاليداتيون_خطأ` | `analytic_continuation.schemas.ValidationError` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_قائمة_ستشيماس` | `analytic_continuation.schemas.list_schemas` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_قائمة_كونفيجس` | `analytic_continuation.schemas.list_configs` | دالة |
| `اناليتيك_كونتينواتيون_ستشيماس_قائمة_يكسامبليس` | `analytic_continuation.schemas.list_examples` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_بول` | `analytic_continuation.continuation.Pole` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_تشيك_ف_هولومورفيك_عند_انولوس` | `analytic_continuation.continuation.check_f_holomorphic_on_annulus` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_كومبوت_كومبوسيتيون` | `analytic_continuation.continuation.compute_composition` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_كومبوت_كونتينواتيون_جريد` | `analytic_continuation.continuation.compute_continuation_grid` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_كومبوسيتيون_نتيجة` | `analytic_continuation.continuation.CompositionResult` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_هولومورفيك_تشيك_إعداد` | `analytic_continuation.continuation.HolomorphicCheckConfig` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_هولومورفيك_تشيك_إعداد_فروم_بيبيلين_إعداد` | `analytic_continuation.continuation.HolomorphicCheckConfig.from_pipeline_config` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_هولومورفيك_تشيك_نتيجة` | `analytic_continuation.continuation.HolomorphicCheckResult` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_ينفيرت_إعداد` | `analytic_continuation.continuation.InvertConfig` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_ينفيرت_إعداد_فروم_بيبيلين_إعداد` | `analytic_continuation.continuation.InvertConfig.from_pipeline_config` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_ينفيرت_ز` | `analytic_continuation.continuation.invert_z` | دالة |
| `اناليتيك_كونتينواتيون_كونتينواتيون_ينفيرت_نتيجة` | `analytic_continuation.continuation.InvertResult` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_بويلد_لاورينت_ماتريكس` | `analytic_continuation.laurent.build_laurent_matrix` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_تشيك_بوليلين_سيمبل` | `analytic_continuation.laurent.check_polyline_simple` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_تشيك_لاورينت_طبّق` | `analytic_continuation.laurent.check_laurent_map` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_حمّل_بوليلين_فروم_يكسبورت` | `analytic_continuation.laurent.load_polyline_from_export` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_ريبارام_كلوسيست_ثيتا` | `analytic_continuation.laurent.reparam_closest_theta` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_ريسامبل_كلوسيد_بوليلين` | `analytic_continuation.laurent.resample_closed_polyline` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_سولف_تيخونوف` | `analytic_continuation.laurent.solve_tikhonov` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_فيت_لاورينت_طبّق` | `analytic_continuation.laurent.fit_laurent_map` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_فيت_نتيجة` | `analytic_continuation.laurent.FitResult` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة` | `analytic_continuation.laurent.LaurentMapResult` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_إلى_لاورينت_طبّق` | `analytic_continuation.laurent.LaurentMapResult.to_laurent_map` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_ديريف` | `analytic_continuation.laurent.LaurentMapResult.deriv` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_ديريف_اري` | `analytic_continuation.laurent.LaurentMapResult.deriv_array` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_فروم_لاورينت_طبّق` | `analytic_continuation.laurent.LaurentMapResult.from_laurent_map` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_يفال` | `analytic_continuation.laurent.LaurentMapResult.eval` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_يفال_اري` | `analytic_continuation.laurent.LaurentMapResult.eval_array` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_فيت_إعداد` | `analytic_continuation.laurent.LaurentFitConfig` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_لاورينت_فيت_إعداد_فروم_بيبيلين_إعداد` | `analytic_continuation.laurent.LaurentFitConfig.from_pipeline_config` | دالة |
| `اناليتيك_كونتينواتيون_لاورينت_يستيمات_دياميتير` | `analytic_continuation.laurent.estimate_diameter` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_بويلد_ميرومورفيك_يكسبريسيون` | `analytic_continuation.meromorphic.build_meromorphic_expression` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_سينجولاريتي` | `analytic_continuation.meromorphic.Singularity` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_سينجولاريتي_إلى_قاموس` | `analytic_continuation.meromorphic.Singularity.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_سينجولاريتي_فروم_بوينت` | `analytic_continuation.meromorphic.Singularity.from_point` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_سينجولاريتي_فروم_قاموس` | `analytic_continuation.meromorphic.Singularity.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير` | `analytic_continuation.meromorphic.MeromorphicBuilder` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_أضف_بول` | `analytic_continuation.meromorphic.MeromorphicBuilder.add_pole` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_أضف_بول_فروم_سكرين` | `analytic_continuation.meromorphic.MeromorphicBuilder.add_pole_from_screen` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_أضف_زيرو` | `analytic_continuation.meromorphic.MeromorphicBuilder.add_zero` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_أضف_زيرو_فروم_سكرين` | `analytic_continuation.meromorphic.MeromorphicBuilder.add_zero_from_screen` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_إلى_قاموس` | `analytic_continuation.meromorphic.MeromorphicBuilder.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_احذف_بول` | `analytic_continuation.meromorphic.MeromorphicBuilder.remove_pole` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_احذف_زيرو` | `analytic_continuation.meromorphic.MeromorphicBuilder.remove_zero` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_امسح` | `analytic_continuation.meromorphic.MeromorphicBuilder.clear` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_بويلد_يكسبريسيون` | `analytic_continuation.meromorphic.MeromorphicBuilder.build_expression` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_فروم_قاموس` | `analytic_continuation.meromorphic.MeromorphicBuilder.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_فروم_بوينتس` | `analytic_continuation.meromorphic.meromorphic_from_points` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_اناليز_بيجيكتيون` | `analytic_continuation.intrinsic_curve.analyze_bijection` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_بريتشيك_كونتاور` | `analytic_continuation.intrinsic_curve.precheck_contour` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_بريتشيك_كونتاور_فروم_سبلين_يكسبورت` | `analytic_continuation.intrinsic_curve.precheck_contour_from_spline_export` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_سجل_بيجيكتيون_بيانات` | `analytic_continuation.intrinsic_curve.LogBijectionData` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_سجل_بيجيكتيون_بيانات_إلى_قاموس` | `analytic_continuation.intrinsic_curve.LogBijectionData.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_سجل_بيجيكتيون_بيانات_فروم_قاموس` | `analytic_continuation.intrinsic_curve.LogBijectionData.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_سوجيست_ينفيرسيون_إعداد` | `analytic_continuation.intrinsic_curve.suggest_inversion_config` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_سيسارو_ريبريسينتاتيون` | `analytic_continuation.intrinsic_curve.CesaroRepresentation` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_سيسارو_ريبريسينتاتيون_إلى_قاموس` | `analytic_continuation.intrinsic_curve.CesaroRepresentation.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_سيسارو_ريبريسينتاتيون_فروم_قاموس` | `analytic_continuation.intrinsic_curve.CesaroRepresentation.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_سيسارو_ريبريسينتاتيون_كابا_عند` | `analytic_continuation.intrinsic_curve.CesaroRepresentation.kappa_at` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبليكسيتي_يستيماتيس` | `analytic_continuation.intrinsic_curve.ComplexityEstimates` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبليكسيتي_يستيماتيس_إلى_قاموس` | `analytic_continuation.intrinsic_curve.ComplexityEstimates.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبليكسيتي_يستيماتيس_سوماري` | `analytic_continuation.intrinsic_curve.ComplexityEstimates.summary` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبليكسيتي_يستيماتيس_فروم_قاموس` | `analytic_continuation.intrinsic_curve.ComplexityEstimates.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبوت_سجل_بيجيكتيون` | `analytic_continuation.intrinsic_curve.compute_log_bijection` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبوت_سيسارو_فورم` | `analytic_continuation.intrinsic_curve.compute_cesaro_form` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبوت_وهيويل_فورم` | `analytic_continuation.intrinsic_curve.compute_whewell_form` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كونتاور_بر_تشيك_نتيجة` | `analytic_continuation.intrinsic_curve.ContourPreCheckResult` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_كونتاور_بر_تشيك_نتيجة_إلى_قاموس` | `analytic_continuation.intrinsic_curve.ContourPreCheckResult.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_وهيويل_ريبريسينتاتيون` | `analytic_continuation.intrinsic_curve.WhewellRepresentation` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_وهيويل_ريبريسينتاتيون_إلى_قاموس` | `analytic_continuation.intrinsic_curve.WhewellRepresentation.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_وهيويل_ريبريسينتاتيون_فروم_قاموس` | `analytic_continuation.intrinsic_curve.WhewellRepresentation.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_وهيويل_ريبريسينتاتيون_في_عند` | `analytic_continuation.intrinsic_curve.WhewellRepresentation.phi_at` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_يستيمات_كومبليكسيتي` | `analytic_continuation.intrinsic_curve.estimate_complexity` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_ينترينسيك_كورف_اناليسيس` | `analytic_continuation.intrinsic_curve.IntrinsicCurveAnalysis` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_ينترينسيك_كورف_اناليسيس_إلى_قاموس` | `analytic_continuation.intrinsic_curve.IntrinsicCurveAnalysis.to_dict` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_ينترينسيك_كورف_اناليسيس_سوماري` | `analytic_continuation.intrinsic_curve.IntrinsicCurveAnalysis.summary` | دالة |
| `اناليتيك_كونتينواتيون_ينترينسيك_كورف_ينترينسيك_كورف_اناليسيس_فروم_قاموس` | `analytic_continuation.intrinsic_curve.IntrinsicCurveAnalysis.from_dict` | دالة |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_IN_بروجريس` | `analytic_continuation.logging_config.TaskStatus.IN_PROGRESS` | ثابت |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_بيندينج` | `analytic_continuation.logging_config.TaskStatus.PENDING` | ثابت |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_سكيبيد` | `analytic_continuation.logging_config.TaskStatus.SKIPPED` | ثابت |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_فيليد` | `analytic_continuation.logging_config.TaskStatus.FAILED` | ثابت |
| `اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_كومبليتيد` | `analytic_continuation.logging_config.TaskStatus.COMPLETED` | ثابت |
