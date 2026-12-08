"""مولّد تلقائياً — مكتبة analytic_continuation لـ APL.

مكتبة analytic_continuation للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية analytic_continuation، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANALYTIC_CONTINUATION_FUNCS = {
    "اناليتيك_كونتينواتيون_أنواع_بوينت": "analytic_continuation.types.Point",
    "اناليتيك_كونتينواتيون_أنواع_بوينت_إلى_قاموس": "analytic_continuation.types.Point.to_dict",
    "اناليتيك_كونتينواتيون_أنواع_بوينت_إلى_كومبليكس": "analytic_continuation.types.Point.to_complex",
    "اناليتيك_كونتينواتيون_أنواع_بوينت_فروم_قاموس": "analytic_continuation.types.Point.from_dict",
    "اناليتيك_كونتينواتيون_أنواع_بوينت_فروم_كومبليكس": "analytic_continuation.types.Point.from_complex",
    "اناليتيك_كونتينواتيون_أنواع_سبلين": "analytic_continuation.types.Spline",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_إلى_قاموس": "analytic_continuation.types.Spline.to_dict",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_باراميتيرس": "analytic_continuation.types.SplineParameters",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_باراميتيرس_إلى_قاموس": "analytic_continuation.types.SplineParameters.to_dict",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_باراميتيرس_فروم_قاموس": "analytic_continuation.types.SplineParameters.from_dict",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_فروم_قاموس": "analytic_continuation.types.Spline.from_dict",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت": "analytic_continuation.types.SplineExport",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_إلى_جسون": "analytic_continuation.types.SplineExport.to_json",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_إلى_قاموس": "analytic_continuation.types.SplineExport.to_dict",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_جلب_بوليلين": "analytic_continuation.types.SplineExport.get_polyline",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_فروم_جسون": "analytic_continuation.types.SplineExport.from_json",
    "اناليتيك_كونتينواتيون_أنواع_سبلين_يكسبورت_فروم_قاموس": "analytic_continuation.types.SplineExport.from_dict",
    "اناليتيك_كونتينواتيون_أنواع_كومبليكس": "analytic_continuation.types.Complex",
    "اناليتيك_كونتينواتيون_أنواع_كومبليكس_إلى_قاموس": "analytic_continuation.types.Complex.to_dict",
    "اناليتيك_كونتينواتيون_أنواع_كومبليكس_إلى_كومبليكس": "analytic_continuation.types.Complex.to_complex",
    "اناليتيك_كونتينواتيون_أنواع_كومبليكس_فروم_قاموس": "analytic_continuation.types.Complex.from_dict",
    "اناليتيك_كونتينواتيون_أنواع_كومبليكس_فروم_كومبليكس": "analytic_continuation.types.Complex.from_complex",
    "اناليتيك_كونتينواتيون_أنواع_لاورينت_طبّق": "analytic_continuation.types.LaurentMap",
    "اناليتيك_كونتينواتيون_أنواع_لاورينت_طبّق_إلى_قاموس": "analytic_continuation.types.LaurentMap.to_dict",
    "اناليتيك_كونتينواتيون_أنواع_لاورينت_طبّق_فروم_قاموس": "analytic_continuation.types.LaurentMap.from_dict",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير": "analytic_continuation.progress.ProgressTracker",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_بدء_ستاج": "analytic_continuation.progress.ProgressTracker.start_stage",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_تزامن_بدء_ستاج": "analytic_continuation.progress.ProgressTracker.sync_start_stage",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_تزامن_حدّث_ستاج": "analytic_continuation.progress.ProgressTracker.sync_update_stage",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_تزامن_كومبليت_ستاج": "analytic_continuation.progress.ProgressTracker.sync_complete_stage",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_جلب_حالة": "analytic_continuation.progress.ProgressTracker.get_state",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_حدّث_ستاج": "analytic_continuation.progress.ProgressTracker.update_stage",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_سكيب_ستاج": "analytic_continuation.progress.ProgressTracker.skip_stage",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_سوبسكريب": "analytic_continuation.progress.ProgressTracker.subscribe",
    "اناليتيك_كونتينواتيون_بروجريس_بروجريس_تراكير_كومبليت_ستاج": "analytic_continuation.progress.ProgressTracker.complete_stage",
    "اناليتيك_كونتينواتيون_بروجريس_ستاج_معلومات": "analytic_continuation.progress.StageInfo",
    "اناليتيك_كونتينواتيون_بروجريس_ستاج_معلومات_إلى_قاموس": "analytic_continuation.progress.StageInfo.to_dict",
    "اناليتيك_كونتينواتيون_بروجريس_فورمات_كلي_بروجريس": "analytic_continuation.progress.format_cli_progress",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_سيسيون": "analytic_continuation.logging_config.PipelineSession",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_سيسيون_إلى_قاموس": "analytic_continuation.logging_config.PipelineSession.to_dict",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير": "analytic_continuation.logging_config.PipelineLogger",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_بدء_تاسك": "analytic_continuation.logging_config.PipelineLogger.start_task",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_بدء_سيسيون": "analytic_continuation.logging_config.PipelineLogger.start_session",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_جد_ريسومابل_سيسيون": "analytic_continuation.logging_config.PipelineLogger.find_resumable_session",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_جلب_سيسيون": "analytic_continuation.logging_config.PipelineLogger.get_session",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_جلب_كورينت_بروجريس": "analytic_continuation.logging_config.PipelineLogger.get_current_progress",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_جلب_مخزّن_كومبوتاتيون": "analytic_continuation.logging_config.PipelineLogger.get_cached_computation",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_حدّث_تاسك": "analytic_continuation.logging_config.PipelineLogger.update_task",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_حدّث_سيسيون_ستاج": "analytic_continuation.logging_config.PipelineLogger.update_session_stage",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_خطأ": "analytic_continuation.logging_config.PipelineLogger.error",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_ديبوج": "analytic_continuation.logging_config.PipelineLogger.debug",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_ذاكرة_مؤقتة_كومبوتاتيون": "analytic_continuation.logging_config.PipelineLogger.cache_computation",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_ريجيستير_بروجريس_رد_نداء": "analytic_continuation.logging_config.PipelineLogger.register_progress_callback",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_قائمة_سيسيونس": "analytic_continuation.logging_config.PipelineLogger.list_sessions",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_كومبليت_تاسك": "analytic_continuation.logging_config.PipelineLogger.complete_task",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_كومبوت_ينبوت_هاش": "analytic_continuation.logging_config.PipelineLogger.compute_input_hash",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_معلومات": "analytic_continuation.logging_config.PipelineLogger.info",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_نهاية_سيسيون": "analytic_continuation.logging_config.PipelineLogger.end_session",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_وارنينج": "analytic_continuation.logging_config.PipelineLogger.warning",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_بيبيلين_لوجير_ونريجيستير_بروجريس_رد_نداء": "analytic_continuation.logging_config.PipelineLogger.unregister_progress_callback",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_بروجريس": "analytic_continuation.logging_config.TaskProgress",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_بروجريس_إلى_قاموس": "analytic_continuation.logging_config.TaskProgress.to_dict",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس": "analytic_continuation.logging_config.TaskStatus",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_جلب_لوجير": "analytic_continuation.logging_config.get_logger",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_ترانسفورم_بارامس": "analytic_continuation.space_adapter.TransformParams",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_ترانسفورم_بارامس_إلى_قاموس": "analytic_continuation.space_adapter.TransformParams.to_dict",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_ترانسفورم_بارامس_فروم_عرض_باوندس": "analytic_continuation.space_adapter.TransformParams.from_view_bounds",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_ترانسفورم_بارامس_فروم_قاموس": "analytic_continuation.space_adapter.TransformParams.from_dict",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير": "analytic_continuation.space_adapter.SpaceAdapter",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_إلى_قاموس": "analytic_continuation.space_adapter.SpaceAdapter.to_dict",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_بان": "analytic_continuation.space_adapter.SpaceAdapter.pan",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_بوينت_إلى_سكرين": "analytic_continuation.space_adapter.SpaceAdapter.transform_point_to_screen",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_بوينت_إلى_لوجيكال": "analytic_continuation.space_adapter.SpaceAdapter.transform_point_to_logical",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_بوينتس_إلى_سكرين": "analytic_continuation.space_adapter.SpaceAdapter.transform_points_to_screen",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_بوينتس_إلى_لوجيكال": "analytic_continuation.space_adapter.SpaceAdapter.transform_points_to_logical",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_سبلين_إلى_سكرين": "analytic_continuation.space_adapter.SpaceAdapter.transform_spline_to_screen",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_سبلين_إلى_لوجيكال": "analytic_continuation.space_adapter.SpaceAdapter.transform_spline_to_logical",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ترانسفورم_سبلين_يكسبورت_إلى_لوجيكال": "analytic_continuation.space_adapter.SpaceAdapter.transform_spline_export_to_logical",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_زوم": "analytic_continuation.space_adapter.SpaceAdapter.zoom",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_سكرين_إلى_كومبليكس": "analytic_continuation.space_adapter.SpaceAdapter.screen_to_complex",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_سكرين_إلى_لوجيكال": "analytic_continuation.space_adapter.SpaceAdapter.screen_to_logical",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_سكرين_ديستانك_إلى_لوجيكال": "analytic_continuation.space_adapter.SpaceAdapter.screen_distance_to_logical",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_فروم_قاموس": "analytic_continuation.space_adapter.SpaceAdapter.from_dict",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_كومبليكس_إلى_سكرين": "analytic_continuation.space_adapter.SpaceAdapter.complex_to_screen",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_لوجيكال_إلى_سكرين": "analytic_continuation.space_adapter.SpaceAdapter.logical_to_screen",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_لوجيكال_ديستانك_إلى_سكرين": "analytic_continuation.space_adapter.SpaceAdapter.logical_distance_to_screen",
    "اناليتيك_كونتينواتيون_سباك_ادابتير_سباك_ادابتير_ويث_بارامس": "analytic_continuation.space_adapter.SpaceAdapter.with_params",
    "اناليتيك_كونتينواتيون_ستشيماس_جلب_إعداد": "analytic_continuation.schemas.get_config",
    "اناليتيك_كونتينواتيون_ستشيماس_جلب_ستشيما": "analytic_continuation.schemas.get_schema",
    "اناليتيك_كونتينواتيون_ستشيماس_جلب_يكسامبل": "analytic_continuation.schemas.get_example",
    "اناليتيك_كونتينواتيون_ستشيماس_ستشيما_نوت_فاوند_خطأ": "analytic_continuation.schemas.SchemaNotFoundError",
    "اناليتيك_كونتينواتيون_ستشيماس_فاليدات": "analytic_continuation.schemas.validate",
    "اناليتيك_كونتينواتيون_ستشيماس_فاليداتيون_خطأ": "analytic_continuation.schemas.ValidationError",
    "اناليتيك_كونتينواتيون_ستشيماس_قائمة_ستشيماس": "analytic_continuation.schemas.list_schemas",
    "اناليتيك_كونتينواتيون_ستشيماس_قائمة_كونفيجس": "analytic_continuation.schemas.list_configs",
    "اناليتيك_كونتينواتيون_ستشيماس_قائمة_يكسامبليس": "analytic_continuation.schemas.list_examples",
    "اناليتيك_كونتينواتيون_كونتينواتيون_بول": "analytic_continuation.continuation.Pole",
    "اناليتيك_كونتينواتيون_كونتينواتيون_تشيك_ف_هولومورفيك_عند_انولوس": "analytic_continuation.continuation.check_f_holomorphic_on_annulus",
    "اناليتيك_كونتينواتيون_كونتينواتيون_كومبوت_كومبوسيتيون": "analytic_continuation.continuation.compute_composition",
    "اناليتيك_كونتينواتيون_كونتينواتيون_كومبوت_كونتينواتيون_جريد": "analytic_continuation.continuation.compute_continuation_grid",
    "اناليتيك_كونتينواتيون_كونتينواتيون_كومبوسيتيون_نتيجة": "analytic_continuation.continuation.CompositionResult",
    "اناليتيك_كونتينواتيون_كونتينواتيون_هولومورفيك_تشيك_إعداد": "analytic_continuation.continuation.HolomorphicCheckConfig",
    "اناليتيك_كونتينواتيون_كونتينواتيون_هولومورفيك_تشيك_إعداد_فروم_بيبيلين_إعداد": "analytic_continuation.continuation.HolomorphicCheckConfig.from_pipeline_config",
    "اناليتيك_كونتينواتيون_كونتينواتيون_هولومورفيك_تشيك_نتيجة": "analytic_continuation.continuation.HolomorphicCheckResult",
    "اناليتيك_كونتينواتيون_كونتينواتيون_ينفيرت_إعداد": "analytic_continuation.continuation.InvertConfig",
    "اناليتيك_كونتينواتيون_كونتينواتيون_ينفيرت_إعداد_فروم_بيبيلين_إعداد": "analytic_continuation.continuation.InvertConfig.from_pipeline_config",
    "اناليتيك_كونتينواتيون_كونتينواتيون_ينفيرت_ز": "analytic_continuation.continuation.invert_z",
    "اناليتيك_كونتينواتيون_كونتينواتيون_ينفيرت_نتيجة": "analytic_continuation.continuation.InvertResult",
    "اناليتيك_كونتينواتيون_لاورينت_بويلد_لاورينت_ماتريكس": "analytic_continuation.laurent.build_laurent_matrix",
    "اناليتيك_كونتينواتيون_لاورينت_تشيك_بوليلين_سيمبل": "analytic_continuation.laurent.check_polyline_simple",
    "اناليتيك_كونتينواتيون_لاورينت_تشيك_لاورينت_طبّق": "analytic_continuation.laurent.check_laurent_map",
    "اناليتيك_كونتينواتيون_لاورينت_حمّل_بوليلين_فروم_يكسبورت": "analytic_continuation.laurent.load_polyline_from_export",
    "اناليتيك_كونتينواتيون_لاورينت_ريبارام_كلوسيست_ثيتا": "analytic_continuation.laurent.reparam_closest_theta",
    "اناليتيك_كونتينواتيون_لاورينت_ريسامبل_كلوسيد_بوليلين": "analytic_continuation.laurent.resample_closed_polyline",
    "اناليتيك_كونتينواتيون_لاورينت_سولف_تيخونوف": "analytic_continuation.laurent.solve_tikhonov",
    "اناليتيك_كونتينواتيون_لاورينت_فيت_لاورينت_طبّق": "analytic_continuation.laurent.fit_laurent_map",
    "اناليتيك_كونتينواتيون_لاورينت_فيت_نتيجة": "analytic_continuation.laurent.FitResult",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة": "analytic_continuation.laurent.LaurentMapResult",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_إلى_لاورينت_طبّق": "analytic_continuation.laurent.LaurentMapResult.to_laurent_map",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_ديريف": "analytic_continuation.laurent.LaurentMapResult.deriv",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_ديريف_اري": "analytic_continuation.laurent.LaurentMapResult.deriv_array",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_فروم_لاورينت_طبّق": "analytic_continuation.laurent.LaurentMapResult.from_laurent_map",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_يفال": "analytic_continuation.laurent.LaurentMapResult.eval",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_طبّق_نتيجة_يفال_اري": "analytic_continuation.laurent.LaurentMapResult.eval_array",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_فيت_إعداد": "analytic_continuation.laurent.LaurentFitConfig",
    "اناليتيك_كونتينواتيون_لاورينت_لاورينت_فيت_إعداد_فروم_بيبيلين_إعداد": "analytic_continuation.laurent.LaurentFitConfig.from_pipeline_config",
    "اناليتيك_كونتينواتيون_لاورينت_يستيمات_دياميتير": "analytic_continuation.laurent.estimate_diameter",
    "اناليتيك_كونتينواتيون_ميرومورفيك_بويلد_ميرومورفيك_يكسبريسيون": "analytic_continuation.meromorphic.build_meromorphic_expression",
    "اناليتيك_كونتينواتيون_ميرومورفيك_سينجولاريتي": "analytic_continuation.meromorphic.Singularity",
    "اناليتيك_كونتينواتيون_ميرومورفيك_سينجولاريتي_إلى_قاموس": "analytic_continuation.meromorphic.Singularity.to_dict",
    "اناليتيك_كونتينواتيون_ميرومورفيك_سينجولاريتي_فروم_بوينت": "analytic_continuation.meromorphic.Singularity.from_point",
    "اناليتيك_كونتينواتيون_ميرومورفيك_سينجولاريتي_فروم_قاموس": "analytic_continuation.meromorphic.Singularity.from_dict",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير": "analytic_continuation.meromorphic.MeromorphicBuilder",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_أضف_بول": "analytic_continuation.meromorphic.MeromorphicBuilder.add_pole",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_أضف_بول_فروم_سكرين": "analytic_continuation.meromorphic.MeromorphicBuilder.add_pole_from_screen",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_أضف_زيرو": "analytic_continuation.meromorphic.MeromorphicBuilder.add_zero",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_أضف_زيرو_فروم_سكرين": "analytic_continuation.meromorphic.MeromorphicBuilder.add_zero_from_screen",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_إلى_قاموس": "analytic_continuation.meromorphic.MeromorphicBuilder.to_dict",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_احذف_بول": "analytic_continuation.meromorphic.MeromorphicBuilder.remove_pole",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_احذف_زيرو": "analytic_continuation.meromorphic.MeromorphicBuilder.remove_zero",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_امسح": "analytic_continuation.meromorphic.MeromorphicBuilder.clear",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_بويلد_يكسبريسيون": "analytic_continuation.meromorphic.MeromorphicBuilder.build_expression",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_بويلدير_فروم_قاموس": "analytic_continuation.meromorphic.MeromorphicBuilder.from_dict",
    "اناليتيك_كونتينواتيون_ميرومورفيك_ميرومورفيك_فروم_بوينتس": "analytic_continuation.meromorphic.meromorphic_from_points",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_اناليز_بيجيكتيون": "analytic_continuation.intrinsic_curve.analyze_bijection",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_بريتشيك_كونتاور": "analytic_continuation.intrinsic_curve.precheck_contour",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_بريتشيك_كونتاور_فروم_سبلين_يكسبورت": "analytic_continuation.intrinsic_curve.precheck_contour_from_spline_export",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_سجل_بيجيكتيون_بيانات": "analytic_continuation.intrinsic_curve.LogBijectionData",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_سجل_بيجيكتيون_بيانات_إلى_قاموس": "analytic_continuation.intrinsic_curve.LogBijectionData.to_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_سجل_بيجيكتيون_بيانات_فروم_قاموس": "analytic_continuation.intrinsic_curve.LogBijectionData.from_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_سوجيست_ينفيرسيون_إعداد": "analytic_continuation.intrinsic_curve.suggest_inversion_config",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_سيسارو_ريبريسينتاتيون": "analytic_continuation.intrinsic_curve.CesaroRepresentation",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_سيسارو_ريبريسينتاتيون_إلى_قاموس": "analytic_continuation.intrinsic_curve.CesaroRepresentation.to_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_سيسارو_ريبريسينتاتيون_فروم_قاموس": "analytic_continuation.intrinsic_curve.CesaroRepresentation.from_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_سيسارو_ريبريسينتاتيون_كابا_عند": "analytic_continuation.intrinsic_curve.CesaroRepresentation.kappa_at",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبليكسيتي_يستيماتيس": "analytic_continuation.intrinsic_curve.ComplexityEstimates",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبليكسيتي_يستيماتيس_إلى_قاموس": "analytic_continuation.intrinsic_curve.ComplexityEstimates.to_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبليكسيتي_يستيماتيس_سوماري": "analytic_continuation.intrinsic_curve.ComplexityEstimates.summary",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبليكسيتي_يستيماتيس_فروم_قاموس": "analytic_continuation.intrinsic_curve.ComplexityEstimates.from_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبوت_سجل_بيجيكتيون": "analytic_continuation.intrinsic_curve.compute_log_bijection",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبوت_سيسارو_فورم": "analytic_continuation.intrinsic_curve.compute_cesaro_form",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كومبوت_وهيويل_فورم": "analytic_continuation.intrinsic_curve.compute_whewell_form",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كونتاور_بر_تشيك_نتيجة": "analytic_continuation.intrinsic_curve.ContourPreCheckResult",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_كونتاور_بر_تشيك_نتيجة_إلى_قاموس": "analytic_continuation.intrinsic_curve.ContourPreCheckResult.to_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_وهيويل_ريبريسينتاتيون": "analytic_continuation.intrinsic_curve.WhewellRepresentation",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_وهيويل_ريبريسينتاتيون_إلى_قاموس": "analytic_continuation.intrinsic_curve.WhewellRepresentation.to_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_وهيويل_ريبريسينتاتيون_فروم_قاموس": "analytic_continuation.intrinsic_curve.WhewellRepresentation.from_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_وهيويل_ريبريسينتاتيون_في_عند": "analytic_continuation.intrinsic_curve.WhewellRepresentation.phi_at",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_يستيمات_كومبليكسيتي": "analytic_continuation.intrinsic_curve.estimate_complexity",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_ينترينسيك_كورف_اناليسيس": "analytic_continuation.intrinsic_curve.IntrinsicCurveAnalysis",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_ينترينسيك_كورف_اناليسيس_إلى_قاموس": "analytic_continuation.intrinsic_curve.IntrinsicCurveAnalysis.to_dict",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_ينترينسيك_كورف_اناليسيس_سوماري": "analytic_continuation.intrinsic_curve.IntrinsicCurveAnalysis.summary",
    "اناليتيك_كونتينواتيون_ينترينسيك_كورف_ينترينسيك_كورف_اناليسيس_فروم_قاموس": "analytic_continuation.intrinsic_curve.IntrinsicCurveAnalysis.from_dict",
}

ANALYTIC_CONTINUATION_CONSTS = {
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_IN_بروجريس": "analytic_continuation.logging_config.TaskStatus.IN_PROGRESS",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_بيندينج": "analytic_continuation.logging_config.TaskStatus.PENDING",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_سكيبيد": "analytic_continuation.logging_config.TaskStatus.SKIPPED",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_فيليد": "analytic_continuation.logging_config.TaskStatus.FAILED",
    "اناليتيك_كونتينواتيون_تسجيل_إعداد_تاسك_ستاتوس_كومبليتيد": "analytic_continuation.logging_config.TaskStatus.COMPLETED",
}

IMPORT_MODULES = ['analytic_continuation', 'analytic_continuation.continuation', 'analytic_continuation.intrinsic_curve', 'analytic_continuation.laurent', 'analytic_continuation.logging_config', 'analytic_continuation.meromorphic', 'analytic_continuation.progress', 'analytic_continuation.schemas', 'analytic_continuation.space_adapter', 'analytic_continuation.types']
IMPORT_CHECK = r"(?<![\w.])(?:analytic_continuation)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANALYTIC_CONTINUATION_HELP = [
    "# analytic_continuation - مكتبة analytic_continuation للغة APL",
]

_ANALYTIC_CONTINUATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _analytic_continuation_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANALYTIC_CONTINUATION_CONSTS:
        return ANALYTIC_CONTINUATION_CONSTS[word]
    if word in ANALYTIC_CONTINUATION_FUNCS:
        return ANALYTIC_CONTINUATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANALYTIC_CONTINUATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANALYTIC_CONTINUATION_TOKEN.sub(_analytic_continuation_replace, text)
