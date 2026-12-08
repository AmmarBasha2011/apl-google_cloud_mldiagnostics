"""مولّد تلقائياً — مكتبة google_cloud_mldiagnostics لـ APL.

مكتبة google_cloud_mldiagnostics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية google_cloud_mldiagnostics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLE_CLOUD_MLDIAGNOSTICS_FUNCS = {
    "جوجل_كلاود_ملدياجنوستيكس_ابي_ملرون_ماتشينيليرنينج_شغّل": "google_cloud_mldiagnostics.api.mlrun.machinelearning_run",
    "جوجل_كلاود_ملدياجنوستيكس_ابي_ملرون_نورماليز_جكس_مسار": "google_cloud_mldiagnostics.api.mlrun.normalize_gcs_path",
    "جوجل_كلاود_ملدياجنوستيكس_ابي_ميتريكس_ريكورد": "google_cloud_mldiagnostics.api.metrics.record",
    "جوجل_كلاود_ملدياجنوستيكس_ابي_ميتريكس_ريكورد_ميتريكس": "google_cloud_mldiagnostics.api.metrics.record_metrics",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_تسجيل_كلينت_تسجيل_كلينت": "google_cloud_mldiagnostics.clients.logging_client.LoggingClient",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_تسجيل_كلينت_تسجيل_كلينت_اكتب_متري": "google_cloud_mldiagnostics.clients.logging_client.LoggingClient.write_metric",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_تسجيل_كلينت_تسجيل_كلينت_اكتب_ميتريكس": "google_cloud_mldiagnostics.clients.logging_client.LoggingClient.write_metrics",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_تسجيل_كلينت_نو_وب_تسجيل_كلينت": "google_cloud_mldiagnostics.clients.logging_client.NoOpLoggingClient",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_تسجيل_كلينت_نو_وب_تسجيل_كلينت_اكتب_متري": "google_cloud_mldiagnostics.clients.logging_client.NoOpLoggingClient.write_metric",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_تسجيل_كلينت_نو_وب_تسجيل_كلينت_اكتب_ميتريكس": "google_cloud_mldiagnostics.clients.logging_client.NoOpLoggingClient.write_metrics",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_سيلف_هوستيد_دياجون_سيرفيك_كلينت_سيلف_هوستيد_دياجون_سيرفيك_كلينت": "google_cloud_mldiagnostics.clients.self_hosted_diagon_service_client.SelfHostedDiagonServiceClient",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_سيلف_هوستيد_دياجون_سيرفيك_كلينت_سيلف_هوستيد_دياجون_سيرفيك_كلينت_إنشاء_بروفيلير_سيسيون": "google_cloud_mldiagnostics.clients.self_hosted_diagon_service_client.SelfHostedDiagonServiceClient.create_profiler_session",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_سيلف_هوستيد_دياجون_سيرفيك_كلينت_سيلف_هوستيد_دياجون_سيرفيك_كلينت_إنشاء_مل_شغّل": "google_cloud_mldiagnostics.clients.self_hosted_diagon_service_client.SelfHostedDiagonServiceClient.create_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_سيلف_هوستيد_دياجون_سيرفيك_كلينت_سيلف_هوستيد_دياجون_سيرفيك_كلينت_حدّث_بروفيلير_سيسيون": "google_cloud_mldiagnostics.clients.self_hosted_diagon_service_client.SelfHostedDiagonServiceClient.update_profiler_session",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_سيلف_هوستيد_دياجون_سيرفيك_كلينت_سيلف_هوستيد_دياجون_سيرفيك_كلينت_حدّث_مل_شغّل": "google_cloud_mldiagnostics.clients.self_hosted_diagon_service_client.SelfHostedDiagonServiceClient.update_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_سيلف_هوستيد_دياجون_سيرفيك_كلينت_سيلف_هوستيد_دياجون_سيرفيك_كلينت_ريسولف_اكتيف_مل_شغّل": "google_cloud_mldiagnostics.clients.self_hosted_diagon_service_client.SelfHostedDiagonServiceClient.resolve_active_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_إنشاء_بروفيلير_سيسيون": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient.create_profiler_session",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_إنشاء_مل_شغّل": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient.create_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_بروتوكول": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClientProtocol",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_بروتوكول_إنشاء_بروفيلير_سيسيون": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClientProtocol.create_profiler_session",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_بروتوكول_إنشاء_مل_شغّل": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClientProtocol.create_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_بروتوكول_حدّث_بروفيلير_سيسيون": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClientProtocol.update_profiler_session",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_بروتوكول_حدّث_مل_شغّل": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClientProtocol.update_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_بروتوكول_ريسولف_اكتيف_مل_شغّل": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClientProtocol.resolve_active_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_جلب_مل_شغّل": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient.get_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_جلب_وبيراتيون": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient.get_operation",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_حدّث_بروفيلير_سيسيون": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient.update_profiler_session",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_حدّث_مل_شغّل": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient.update_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_ريسولف_اكتيف_جك_مل_شغّل": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient.resolve_active_gke_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كلينتس_كونترول_بلان_كلينت_كونترول_بلان_كلينت_ريسولف_اكتيف_مل_شغّل": "google_cloud_mldiagnostics.clients.control_plane_client.ControlPlaneClient.resolve_active_ml_run",
    "جوجل_كلاود_ملدياجنوستيكس_كور_إنشاء_ملرون_إنشاء_جك_ورل": "google_cloud_mldiagnostics.core.create_mlrun.create_gke_url",
    "جوجل_كلاود_ملدياجنوستيكس_كور_إنشاء_ملرون_إنشاء_دياجنوستيكس_ورل": "google_cloud_mldiagnostics.core.create_mlrun.create_diagnostics_url",
    "جوجل_كلاود_ملدياجنوستيكس_كور_إنشاء_ملرون_إنشاء_كسبروف_ورل": "google_cloud_mldiagnostics.core.create_mlrun.create_xprof_url",
    "جوجل_كلاود_ملدياجنوستيكس_كور_إنشاء_ملرون_ينيتياليز_ملرون": "google_cloud_mldiagnostics.core.create_mlrun.initialize_mlrun",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلب_آخر_وبداتيد_شغّل": "google_cloud_mldiagnostics.core.global_manager.get_last_updated_run",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلب_بروفيل_أساس_دير": "google_cloud_mldiagnostics.core.global_manager.get_profile_base_dir",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلب_تسجيل_كلينت": "google_cloud_mldiagnostics.core.global_manager.get_logging_client",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلب_جلوبال_شغّل_ماناجير": "google_cloud_mldiagnostics.core.global_manager.get_global_run_manager",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلب_كورينت_شغّل": "google_cloud_mldiagnostics.core.global_manager.get_current_run",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلب_كورينت_شغّل_يد": "google_cloud_mldiagnostics.core.global_manager.get_current_run_id",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلوبال_شغّل_ماناجير": "google_cloud_mldiagnostics.core.global_manager.GlobalRunManager",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلوبال_شغّل_ماناجير_إنشاء_ور_حدّث_بروفيلير_سيسيون": "google_cloud_mldiagnostics.core.global_manager.GlobalRunManager.create_or_update_profiler_session",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلوبال_شغّل_ماناجير_امسح": "google_cloud_mldiagnostics.core.global_manager.GlobalRunManager.clear",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلوبال_شغّل_ماناجير_جلب_ينستانك": "google_cloud_mldiagnostics.core.global_manager.GlobalRunManager.get_instance",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلوبال_شغّل_ماناجير_هل_ينيتياليزيد": "google_cloud_mldiagnostics.core.global_manager.GlobalRunManager.is_initialized",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلوبال_شغّل_ماناجير_يملك_اكتيف_شغّل": "google_cloud_mldiagnostics.core.global_manager.GlobalRunManager.has_active_run",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلوبال_شغّل_ماناجير_ينسور_شغّل_سينسيد": "google_cloud_mldiagnostics.core.global_manager.GlobalRunManager.ensure_run_synced",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_جلوبال_شغّل_ماناجير_ينيتياليز": "google_cloud_mldiagnostics.core.global_manager.GlobalRunManager.initialize",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_ريجيستير_شغّل": "google_cloud_mldiagnostics.core.global_manager.register_run",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_ينسور_شغّل_سينسيد": "google_cloud_mldiagnostics.core.global_manager.ensure_run_synced",
    "جوجل_كلاود_ملدياجنوستيكس_كور_جلوبال_ماناجير_ينيتياليز_ويث_ملرون": "google_cloud_mldiagnostics.core.global_manager.initialize_with_mlrun",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين_إيقاف_تراك": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine.stop_trace",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين_إيقاف_سيرفير": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine.stop_server",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين_بدء_تراك": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine.start_trace",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين_بدء_سيرفير": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine.start_server",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين_جلب_تراك_كونتيكست": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine.get_trace_context",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين_سينتشرونيز_رانكس": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine.synchronize_ranks",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين_شاولد_ريبورت_سيسيون": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine.should_report_session",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_أساس_بروفيلير_ينجين_يكسيت_تراك_كونتيكست": "google_cloud_mldiagnostics.core.xprof.BaseProfilerEngine.exit_trace_context",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_إيقاف_عند_ديماند_كسبروف": "google_cloud_mldiagnostics.core.xprof.stop_on_demand_xprof",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بدء_عند_ديماند_كسبروف": "google_cloud_mldiagnostics.core.xprof.start_on_demand_xprof",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروفيلينج_حالة": "google_cloud_mldiagnostics.core.xprof.ProfilingState",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروكسي_جلب_ينتيرنال_بورت": "google_cloud_mldiagnostics.core.xprof_proxy.get_internal_port",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروكسي_عند_ديماند_كسبروف_بروكسي_سيرفير": "google_cloud_mldiagnostics.core.xprof_proxy.OnDemandXprofProxyServer",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروكسي_عند_ديماند_كسبروف_بروكسي_سيرفير_إيقاف": "google_cloud_mldiagnostics.core.xprof_proxy.OnDemandXprofProxyServer.stop",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروكسي_عند_ديماند_كسبروف_بروكسي_سيرفير_بدء": "google_cloud_mldiagnostics.core.xprof_proxy.OnDemandXprofProxyServer.start",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروكسي_عند_ديماند_كسبروف_بروكسي_هاندلير": "google_cloud_mldiagnostics.core.xprof_proxy.OnDemandXprofProxyHandler",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروكسي_عند_ديماند_كسبروف_بروكسي_هاندلير_سيرفيك": "google_cloud_mldiagnostics.core.xprof_proxy.OnDemandXprofProxyHandler.service",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين_إيقاف_تراك": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine.stop_trace",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين_إيقاف_سيرفير": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine.stop_server",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين_بدء_تراك": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine.start_trace",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين_بدء_سيرفير": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine.start_server",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين_جلب_تراك_كونتيكست": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine.get_trace_context",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين_سينتشرونيز_رانكس": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine.synchronize_ranks",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين_شاولد_ريبورت_سيسيون": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine.should_report_session",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بي_تورتش_بروفيلير_ينجين_يكسيت_تراك_كونتيكست": "google_cloud_mldiagnostics.core.xprof.PyTorchProfilerEngine.exit_trace_context",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جاكس_بروفيلير_ينجين": "google_cloud_mldiagnostics.core.xprof.JaxProfilerEngine",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جاكس_بروفيلير_ينجين_إيقاف_تراك": "google_cloud_mldiagnostics.core.xprof.JaxProfilerEngine.stop_trace",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جاكس_بروفيلير_ينجين_إيقاف_سيرفير": "google_cloud_mldiagnostics.core.xprof.JaxProfilerEngine.stop_server",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جاكس_بروفيلير_ينجين_بدء_تراك": "google_cloud_mldiagnostics.core.xprof.JaxProfilerEngine.start_trace",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جاكس_بروفيلير_ينجين_بدء_سيرفير": "google_cloud_mldiagnostics.core.xprof.JaxProfilerEngine.start_server",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جاكس_بروفيلير_ينجين_جلب_تراك_كونتيكست": "google_cloud_mldiagnostics.core.xprof.JaxProfilerEngine.get_trace_context",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جاكس_بروفيلير_ينجين_شاولد_ريبورت_سيسيون": "google_cloud_mldiagnostics.core.xprof.JaxProfilerEngine.should_report_session",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جاكس_بروفيلير_ينجين_يكسيت_تراك_كونتيكست": "google_cloud_mldiagnostics.core.xprof.JaxProfilerEngine.exit_trace_context",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_جلب_بروفيلير_ينجين": "google_cloud_mldiagnostics.core.xprof.get_profiler_engine",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_كسبروف": "google_cloud_mldiagnostics.core.xprof.Xprof",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_كسبروف_إيقاف": "google_cloud_mldiagnostics.core.xprof.Xprof.stop",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_كسبروف_بدء": "google_cloud_mldiagnostics.core.xprof.Xprof.start",
    "جوجل_كلاود_ملدياجنوستيكس_كور_ميتريكس_ميتريكس_ريكوردير_ثريد": "google_cloud_mldiagnostics.core.metrics.MetricsRecorderThread",
    "جوجل_كلاود_ملدياجنوستيكس_كور_ميتريكس_ميتريكس_ريكوردير_ثريد_إيقاف": "google_cloud_mldiagnostics.core.metrics.MetricsRecorderThread.stop",
    "جوجل_كلاود_ملدياجنوستيكس_كور_ميتريكس_ميتريكس_ريكوردير_ثريد_بدء": "google_cloud_mldiagnostics.core.metrics.MetricsRecorderThread.start",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_متري_أنواع_اكسيليراتور_نوع": "google_cloud_mldiagnostics.custom_types.metric_types.AcceleratorType",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_متري_أنواع_متري_نوع": "google_cloud_mldiagnostics.custom_types.metric_types.MetricType",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_ML_شغّل": "google_cloud_mldiagnostics.custom_types.mlrun_types.MLRun",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_إعداد_قاموس": "google_cloud_mldiagnostics.custom_types.mlrun_types.ConfigDict",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_إعداد_قاموس_حدّث": "google_cloud_mldiagnostics.custom_types.mlrun_types.ConfigDict.update",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_ابليكاتيون_فراميورك": "google_cloud_mldiagnostics.custom_types.mlrun_types.ApplicationFramework",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_اكسيليراتور_ورتشيستراتور": "google_cloud_mldiagnostics.custom_types.mlrun_types.AcceleratorOrchestrator",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_رل_ورتشيستراتور": "google_cloud_mldiagnostics.custom_types.mlrun_types.RlOrchestrator",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_سيرفينج_ينجين": "google_cloud_mldiagnostics.custom_types.mlrun_types.ServingEngine",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_شغّل_فاس": "google_cloud_mldiagnostics.custom_types.mlrun_types.RunPhase",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_فراميورك": "google_cloud_mldiagnostics.custom_types.mlrun_types.Framework",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_نورماليز_ك_8_س_وركلود_كيند": "google_cloud_mldiagnostics.custom_types.mlrun_types.normalize_k8s_workload_kind",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_ورتشيستراتور": "google_cloud_mldiagnostics.custom_types.mlrun_types.Orchestrator",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_يكسيبتيونس_ML_دياجنوستيك_خطأ": "google_cloud_mldiagnostics.custom_types.exceptions.MLDiagnosticError",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_يكسيبتيونس_ML_شغّل_كونفيجوراتيون_خطأ": "google_cloud_mldiagnostics.custom_types.exceptions.MLRunConfigurationError",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_يكسيبتيونس_بروفيلينج_خطأ": "google_cloud_mldiagnostics.custom_types.exceptions.ProfilingError",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_يكسيبتيونس_ريكوردينج_خطأ": "google_cloud_mldiagnostics.custom_types.exceptions.RecordingError",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_يكسيبتيونس_كونترول_بلان_كلينت_نوت_ينيتياليزيد_خطأ": "google_cloud_mldiagnostics.custom_types.exceptions.ControlPlaneClientNotInitializedError",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_يكسيبتيونس_نو_اكتيف_شغّل_خطأ": "google_cloud_mldiagnostics.custom_types.exceptions.NoActiveRunError",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_إعداد_وتيلس_جبو_هاردوار_إعداد": "google_cloud_mldiagnostics.utils.config_utils.GpuHardwareConfig",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_إعداد_وتيلس_جبو_هاردوار_إعداد_جلب_إعداد": "google_cloud_mldiagnostics.utils.config_utils.GpuHardwareConfig.get_config",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_إعداد_وتيلس_جلب_اكسيليراتور_نوع": "google_cloud_mldiagnostics.utils.config_utils.get_accelerator_type",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_إعداد_وتيلس_جلب_سوفتوار_إعداد": "google_cloud_mldiagnostics.utils.config_utils.get_software_config",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_إعداد_وتيلس_جلب_هاردوار_إعداد": "google_cloud_mldiagnostics.utils.config_utils.get_hardware_config",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_إعداد_وتيلس_سانيتيز_إعداد": "google_cloud_mldiagnostics.utils.config_utils.sanitize_config",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_إعداد_وتيلس_ينف_فار_تبو_هاردوار_إعداد": "google_cloud_mldiagnostics.utils.config_utils.EnvVarTpuHardwareConfig",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_إعداد_وتيلس_ينف_فار_تبو_هاردوار_إعداد_جلب_إعداد": "google_cloud_mldiagnostics.utils.config_utils.EnvVarTpuHardwareConfig.get_config",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_تشيك_يمبورتس_تشيك_ملف": "google_cloud_mldiagnostics.utils.check_imports.check_file",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_تشيك_يمبورتس_مل_فراميورك_يمبورت_فيسيتور": "google_cloud_mldiagnostics.utils.check_imports.MlFrameworkImportVisitor",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_تشيك_يمبورتس_مل_فراميورك_يمبورت_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "google_cloud_mldiagnostics.utils.check_imports.MlFrameworkImportVisitor.visit_AsyncFunctionDef",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_تشيك_يمبورتس_مل_فراميورك_يمبورت_فيسيتور_فيسيت_فونكتيون_ديف": "google_cloud_mldiagnostics.utils.check_imports.MlFrameworkImportVisitor.visit_FunctionDef",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_تشيك_يمبورتس_مل_فراميورك_يمبورت_فيسيتور_فيسيت_يمبورت": "google_cloud_mldiagnostics.utils.check_imports.MlFrameworkImportVisitor.visit_Import",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_تشيك_يمبورتس_مل_فراميورك_يمبورت_فيسيتور_فيسيت_يمبورت_فروم": "google_cloud_mldiagnostics.utils.check_imports.MlFrameworkImportVisitor.visit_ImportFrom",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_تشيك_يمبورتس_مين": "google_cloud_mldiagnostics.utils.check_imports.main",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_جكب_جلب_بروجيكت_يد": "google_cloud_mldiagnostics.utils.gcp.get_project_id",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_جكب_جلب_تبو_اكسيليراتور_نوع": "google_cloud_mldiagnostics.utils.gcp.get_tpu_accelerator_type",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_جكب_جلب_ينستانك_اتريبوت": "google_cloud_mldiagnostics.utils.gcp.get_instance_attribute",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_جكب_جلب_ينستانك_ريجيون": "google_cloud_mldiagnostics.utils.gcp.get_instance_region",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_جكب_جلب_ينستانك_زون": "google_cloud_mldiagnostics.utils.gcp.get_instance_zone",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_جكب_جلب_ينستانك_ميتاداتا": "google_cloud_mldiagnostics.utils.gcp.get_instance_metadata",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_جكب_فاليدات_ريجيون": "google_cloud_mldiagnostics.utils.gcp.validate_region",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_جكب_يكستراكت_ريجيون_فروم_لوكاتيون": "google_cloud_mldiagnostics.utils.gcp.extract_region_from_location",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_شغّل_فاس_وتيلس_شغّل_فاس_مونيتور": "google_cloud_mldiagnostics.utils.run_phase_utils.RunPhaseMonitor",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_شغّل_فاس_وتيلس_شغّل_فاس_مونيتور_بدء": "google_cloud_mldiagnostics.utils.run_phase_utils.RunPhaseMonitor.start",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_شغّل_فاس_وتيلس_شغّل_فاس_مونيتور_جلب_اكتيف_مونيتور": "google_cloud_mldiagnostics.utils.run_phase_utils.RunPhaseMonitor.get_active_monitor",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_شغّل_فاس_وتيلس_شغّل_فاس_مونيتور_حدّث_مل_شغّل_ويث_فاس": "google_cloud_mldiagnostics.utils.run_phase_utils.RunPhaseMonitor.update_ml_run_with_phase",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_شغّل_فاس_وتيلس_شغّل_فاس_مونيتور_ريجيستير_كلينوب_هاندلير": "google_cloud_mldiagnostics.utils.run_phase_utils.RunPhaseMonitor.register_cleanup_handler",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_شغّل_فاس_وتيلس_شغّل_فاس_مونيتور_يكسيت_كلينوب": "google_cloud_mldiagnostics.utils.run_phase_utils.RunPhaseMonitor.exit_cleanup",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_متري_وتيلس_جلب_تبو_تينسوركور_وتيليزاتيون": "google_cloud_mldiagnostics.utils.metric_utils.get_tpu_tensorcore_utilization",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_متري_وتيلس_جلب_تبو_دوتي_دورة": "google_cloud_mldiagnostics.utils.metric_utils.get_tpu_duty_cycle",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_متري_وتيلس_جلب_هبم_وتيليزاتيون": "google_cloud_mldiagnostics.utils.metric_utils.get_hbm_utilization",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_متري_وتيلس_جلب_هوست_كبو_وتيليزاتيون": "google_cloud_mldiagnostics.utils.metric_utils.get_host_cpu_utilization",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_متري_وتيلس_جلب_هوست_ميموري_وتيليزاتيون": "google_cloud_mldiagnostics.utils.metric_utils.get_host_memory_utilization",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جد_بروفيلير_تارجيت": "google_cloud_mldiagnostics.utils.host_utils.find_profiler_target",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_اكسيليراتور_نوع": "google_cloud_mldiagnostics.utils.host_utils.get_accelerator_type",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_بروسيس_فهرس": "google_cloud_mldiagnostics.utils.host_utils.get_process_index",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_لوكال_بروسيس_فهرس": "google_cloud_mldiagnostics.utils.host_utils.get_local_process_index",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_لوكال_ورلد_حجم": "google_cloud_mldiagnostics.utils.host_utils.get_local_world_size",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_هوستنام": "google_cloud_mldiagnostics.utils.host_utils.get_hostname",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_وركلود_تارجيتس": "google_cloud_mldiagnostics.utils.host_utils.get_workload_targets",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_وركلود_ديتيلس": "google_cloud_mldiagnostics.utils.host_utils.get_workload_details",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_يدينتيفير": "google_cloud_mldiagnostics.utils.host_utils.get_identifier",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_جلب_ينستانك_يد": "google_cloud_mldiagnostics.utils.host_utils.get_instance_id",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_سانيتيز_يدينتيفير": "google_cloud_mldiagnostics.utils.host_utils.sanitize_identifier",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_هل_جك_وركلود_ديتيلس": "google_cloud_mldiagnostics.utils.host_utils.is_gke_workload_details",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_هل_لوكال_ماستير_بروسيس": "google_cloud_mldiagnostics.utils.host_utils.is_local_master_process",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_هل_ماستير_هوست": "google_cloud_mldiagnostics.utils.host_utils.is_master_host",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_هوست_وتيلس_يفيكتيف_سيسيون_يد": "google_cloud_mldiagnostics.utils.host_utils.effective_session_id",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_ورتشيستراتور_وتيلس_ديتيكت_ورتشيستراتور": "google_cloud_mldiagnostics.utils.orchestrator_utils.detect_orchestrator",
}

GOOGLE_CLOUD_MLDIAGNOSTICS_CONSTS = {
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروكسي_افتراضي_BASE_ينتيرنال_PORT": "google_cloud_mldiagnostics.core.xprof_proxy.DEFAULT_BASE_INTERNAL_PORT",
    "جوجل_كلاود_ملدياجنوستيكس_كور_كسبروف_بروكسي_بروفيل_ميثود": "google_cloud_mldiagnostics.core.xprof_proxy.PROFILE_METHOD",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_SLURM_وركلود_KIND": "google_cloud_mldiagnostics.custom_types.mlrun_types.SLURM_WORKLOAD_KIND",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_ورتشيستراتور_GKE": "google_cloud_mldiagnostics.custom_types.mlrun_types.Orchestrator.GKE",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_ورتشيستراتور_NONE": "google_cloud_mldiagnostics.custom_types.mlrun_types.Orchestrator.NONE",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_ورتشيستراتور_SLURM": "google_cloud_mldiagnostics.custom_types.mlrun_types.Orchestrator.SLURM",
    "جوجل_كلاود_ملدياجنوستيكس_كوستوم_أنواع_ملرون_أنواع_ورتشيستراتور_كوستوم": "google_cloud_mldiagnostics.custom_types.mlrun_types.Orchestrator.CUSTOM",
    "جوجل_كلاود_ملدياجنوستيكس_وتيلس_تشيك_يمبورتس_OPT_OUT_كومينت": "google_cloud_mldiagnostics.utils.check_imports.OPT_OUT_COMMENT",
}

IMPORT_MODULES = ['google_cloud_mldiagnostics', 'google_cloud_mldiagnostics.api.metrics', 'google_cloud_mldiagnostics.api.mlrun', 'google_cloud_mldiagnostics.clients.control_plane_client', 'google_cloud_mldiagnostics.clients.logging_client', 'google_cloud_mldiagnostics.clients.self_hosted_diagon_service_client', 'google_cloud_mldiagnostics.core.create_mlrun', 'google_cloud_mldiagnostics.core.global_manager', 'google_cloud_mldiagnostics.core.metrics', 'google_cloud_mldiagnostics.core.xprof', 'google_cloud_mldiagnostics.core.xprof_proxy', 'google_cloud_mldiagnostics.custom_types.exceptions', 'google_cloud_mldiagnostics.custom_types.metric_types', 'google_cloud_mldiagnostics.custom_types.mlrun_types', 'google_cloud_mldiagnostics.utils.check_imports', 'google_cloud_mldiagnostics.utils.config_utils', 'google_cloud_mldiagnostics.utils.gcp', 'google_cloud_mldiagnostics.utils.host_utils', 'google_cloud_mldiagnostics.utils.metric_utils', 'google_cloud_mldiagnostics.utils.orchestrator_utils', 'google_cloud_mldiagnostics.utils.run_phase_utils']
IMPORT_CHECK = r"(?<![\w.])(?:google_cloud_mldiagnostics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLE_CLOUD_MLDIAGNOSTICS_HELP = [
    "# google_cloud_mldiagnostics - مكتبة google_cloud_mldiagnostics للغة APL",
]

_GOOGLE_CLOUD_MLDIAGNOSTICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _google_cloud_mldiagnostics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLE_CLOUD_MLDIAGNOSTICS_CONSTS:
        return GOOGLE_CLOUD_MLDIAGNOSTICS_CONSTS[word]
    if word in GOOGLE_CLOUD_MLDIAGNOSTICS_FUNCS:
        return GOOGLE_CLOUD_MLDIAGNOSTICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLE_CLOUD_MLDIAGNOSTICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLE_CLOUD_MLDIAGNOSTICS_TOKEN.sub(_google_cloud_mldiagnostics_replace, text)
