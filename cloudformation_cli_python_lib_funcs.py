"""مولّد تلقائياً — مكتبة cloudformation_cli_python_lib لـ APL.

مكتبة cloudformation_cli_python_lib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cloudformation_cli_python_lib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLOUDFORMATION_CLI_PYTHON_LIB_FUNCS = {
    "كلاودفورماتيون_كلي_بيثون_ليب_بوتو_3_بروكسي_سيسيون_بروكسي": "cloudformation_cli_python_lib.boto3_proxy.SessionProxy",
    "كلاودفورماتيون_كلي_بيثون_ليب_ريساورك_ريساورك": "cloudformation_cli_python_lib.resource.Resource",
    "كلاودفورماتيون_كلي_بيثون_ليب_ريساورك_ريساورك_تيست_ينتريبوينت": "cloudformation_cli_python_lib.resource.Resource.test_entrypoint",
    "كلاودفورماتيون_كلي_بيثون_ليب_ريساورك_ريساورك_هاندلير": "cloudformation_cli_python_lib.resource.Resource.handler",
    "كلاودفورماتيون_كلي_بيثون_ليب_ريكاست_جلب_فوروارد_ريف_نوع": "cloudformation_cli_python_lib.recast.get_forward_ref_type",
    "كلاودفورماتيون_كلي_بيثون_ليب_ريكاست_ريكاست_وبجيكت": "cloudformation_cli_python_lib.recast.recast_object",
    "كلاودفورماتيون_كلي_بيثون_ليب_ريكاست_كاست_تسلسل_عنصر": "cloudformation_cli_python_lib.recast.cast_sequence_item",
    "كلاودفورماتيون_كلي_بيثون_ليب_سجل_ديليفيري_بروفيدير_سجل_هاندلير": "cloudformation_cli_python_lib.log_delivery.ProviderLogHandler",
    "كلاودفورماتيون_كلي_بيثون_ليب_سجل_ديليفيري_بروفيدير_سجل_هاندلير_سيتوب": "cloudformation_cli_python_lib.log_delivery.ProviderLogHandler.setup",
    "كلاودفورماتيون_كلي_بيثون_ليب_سجل_ديليفيري_بروفيدير_سجل_هاندلير_يميت": "cloudformation_cli_python_lib.log_delivery.ProviderLogHandler.emit",
    "كلاودفورماتيون_كلي_بيثون_ليب_سجل_ديليفيري_بروفيدير_صفّي": "cloudformation_cli_python_lib.log_delivery.ProviderFilter",
    "كلاودفورماتيون_كلي_بيثون_ليب_سجل_ديليفيري_بروفيدير_صفّي_صفّي": "cloudformation_cli_python_lib.log_delivery.ProviderFilter.filter",
    "كلاودفورماتيون_كلي_بيثون_ليب_سجل_ديليفيري_هوك_بروفيدير_سجل_هاندلير": "cloudformation_cli_python_lib.log_delivery.HookProviderLogHandler",
    "كلاودفورماتيون_كلي_بيثون_ليب_سجل_ديليفيري_هوك_بروفيدير_سجل_هاندلير_سيتوب": "cloudformation_cli_python_lib.log_delivery.HookProviderLogHandler.setup",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_فورمات_ديمينسيونس": "cloudformation_cli_python_lib.metrics.format_dimensions",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير": "cloudformation_cli_python_lib.metrics.MetricsPublisher",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بروكسي": "cloudformation_cli_python_lib.metrics.MetricsPublisherProxy",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بروكسي_أضف_ميتريكس_بوبليشير": "cloudformation_cli_python_lib.metrics.MetricsPublisherProxy.add_metrics_publisher",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بروكسي_أضف_هوك_ميتريكس_بوبليشير": "cloudformation_cli_python_lib.metrics.MetricsPublisherProxy.add_hook_metrics_publisher",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بروكسي_بوبليش_استثناء_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisherProxy.publish_exception_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بروكسي_بوبليش_دوراتيون_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisherProxy.publish_duration_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بروكسي_بوبليش_سجل_ديليفيري_استثناء_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisherProxy.publish_log_delivery_exception_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بروكسي_بوبليش_ينفوكاتيون_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisherProxy.publish_invocation_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بوبليش_استثناء_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisher.publish_exception_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بوبليش_دوراتيون_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisher.publish_duration_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بوبليش_سجل_ديليفيري_استثناء_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisher.publish_log_delivery_exception_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بوبليش_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisher.publish_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_ميتريكس_بوبليشير_بوبليش_ينفوكاتيون_متري": "cloudformation_cli_python_lib.metrics.MetricsPublisher.publish_invocation_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_هوك_ميتريكس_بوبليشير": "cloudformation_cli_python_lib.metrics.HookMetricsPublisher",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_هوك_ميتريكس_بوبليشير_بوبليش_استثناء_متري": "cloudformation_cli_python_lib.metrics.HookMetricsPublisher.publish_exception_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_هوك_ميتريكس_بوبليشير_بوبليش_دوراتيون_متري": "cloudformation_cli_python_lib.metrics.HookMetricsPublisher.publish_duration_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_هوك_ميتريكس_بوبليشير_بوبليش_سجل_ديليفيري_استثناء_متري": "cloudformation_cli_python_lib.metrics.HookMetricsPublisher.publish_log_delivery_exception_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_هوك_ميتريكس_بوبليشير_بوبليش_ينفوكاتيون_متري": "cloudformation_cli_python_lib.metrics.HookMetricsPublisher.publish_invocation_metric",
    "كلاودفورماتيون_كلي_بيثون_ليب_هوك_هوك": "cloudformation_cli_python_lib.hook.Hook",
    "كلاودفورماتيون_كلي_بيثون_ليب_هوك_هوك_تيست_ينتريبوينت": "cloudformation_cli_python_lib.hook.Hook.test_entrypoint",
    "كلاودفورماتيون_كلي_بيثون_ليب_هوك_هوك_هاندلير": "cloudformation_cli_python_lib.hook.Hook.handler",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_تيست_يفينت": "cloudformation_cli_python_lib.utils.TestEvent",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ديسيرياليز_قائمة": "cloudformation_cli_python_lib.utils.deserialize_list",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ريكويست_بيانات": "cloudformation_cli_python_lib.utils.RequestData",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ريكويست_بيانات_ديسيرياليز": "cloudformation_cli_python_lib.utils.RequestData.deserialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ريكويست_بيانات_سيرياليز": "cloudformation_cli_python_lib.utils.RequestData.serialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_كريدينتيالس": "cloudformation_cli_python_lib.utils.Credentials",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_كيتشين_سينك_ينكودير": "cloudformation_cli_python_lib.utils.KitchenSinkEncoder",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_كيتشين_سينك_ينكودير_افتراضي": "cloudformation_cli_python_lib.utils.KitchenSinkEncoder.default",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_لامبدا_كونتيكست": "cloudformation_cli_python_lib.utils.LambdaContext",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هاندلير_ريكويست": "cloudformation_cli_python_lib.utils.HandlerRequest",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هاندلير_ريكويست_ديسيرياليز": "cloudformation_cli_python_lib.utils.HandlerRequest.deserialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هاندلير_ريكويست_سيرياليز": "cloudformation_cli_python_lib.utils.HandlerRequest.serialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_تيست_يفينت": "cloudformation_cli_python_lib.utils.HookTestEvent",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ريكويست_بيانات": "cloudformation_cli_python_lib.utils.HookRequestData",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ريكويست_بيانات_ديسيرياليز": "cloudformation_cli_python_lib.utils.HookRequestData.deserialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ريكويست_بيانات_سيرياليز": "cloudformation_cli_python_lib.utils.HookRequestData.serialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ريكويست_بيانات_هل_هوك_ينفوكاتيون_بيلود_ريموت": "cloudformation_cli_python_lib.utils.HookRequestData.is_hook_invocation_payload_remote",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ريكويست_كونتيكست": "cloudformation_cli_python_lib.utils.HookRequestContext",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ريكويست_كونتيكست_ديسيرياليز": "cloudformation_cli_python_lib.utils.HookRequestContext.deserialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ريكويست_كونتيكست_سيرياليز": "cloudformation_cli_python_lib.utils.HookRequestContext.serialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ينفوكاتيون_ريكويست": "cloudformation_cli_python_lib.utils.HookInvocationRequest",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ينفوكاتيون_ريكويست_ديسيرياليز": "cloudformation_cli_python_lib.utils.HookInvocationRequest.deserialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_هوك_ينفوكاتيون_ريكويست_سيرياليز": "cloudformation_cli_python_lib.utils.HookInvocationRequest.serialize",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ونموديليد_ريكويست": "cloudformation_cli_python_lib.utils.UnmodelledRequest",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ونموديليد_ريكويست_إلى_موديليد": "cloudformation_cli_python_lib.utils.UnmodelledRequest.to_modelled",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ونموديليد_ريكويست_جلب_قسّم": "cloudformation_cli_python_lib.utils.UnmodelledRequest.get_partition",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ونموديليد_هوك_ريكويست": "cloudformation_cli_python_lib.utils.UnmodelledHookRequest",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_ونموديليد_هوك_ريكويست_إلى_موديليد": "cloudformation_cli_python_lib.utils.UnmodelledHookRequest.to_modelled",
    "كلاودفورماتيون_كلي_بيثون_ليب_يدينتيفير_وتيلس_جينيرات_ريساورك_يدينتيفير": "cloudformation_cli_python_lib.identifier_utils.generate_resource_identifier",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_اكسيس_دينيد": "cloudformation_cli_python_lib.exceptions.AccessDenied",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_الريدي_يكسيستس": "cloudformation_cli_python_lib.exceptions.AlreadyExists",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_ثروتلينج": "cloudformation_cli_python_lib.exceptions.Throttling",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_جينيرال_سيرفيك_استثناء": "cloudformation_cli_python_lib.exceptions.GeneralServiceException",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_ريساورك_كونفليكت": "cloudformation_cli_python_lib.exceptions.ResourceConflict",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_سيرفيك_حد_يكسيديد": "cloudformation_cli_python_lib.exceptions.ServiceLimitExceeded",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_سيرفيك_ينتيرنال_خطأ": "cloudformation_cli_python_lib.exceptions.ServiceInternalError",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_نوت_ستابيليزيد": "cloudformation_cli_python_lib.exceptions.NotStabilized",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_نوت_فاوند": "cloudformation_cli_python_lib.exceptions.NotFound",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_نوت_وبداتابل": "cloudformation_cli_python_lib.exceptions.NotUpdatable",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_نون_كومبليانت": "cloudformation_cli_python_lib.exceptions.NonCompliant",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_نيتورك_فيلور": "cloudformation_cli_python_lib.exceptions.NetworkFailure",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_هاندلير_ينتيرنال_فيلور": "cloudformation_cli_python_lib.exceptions.HandlerInternalFailure",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_ونسوبورتيد_تارجيت": "cloudformation_cli_python_lib.exceptions.UnsupportedTarget",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_ونكنون": "cloudformation_cli_python_lib.exceptions.Unknown",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_ينتيرنال_فيلور": "cloudformation_cli_python_lib.exceptions.InternalFailure",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_ينفاليد_ريكويست": "cloudformation_cli_python_lib.exceptions.InvalidRequest",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_ينفاليد_كريدينتيالس": "cloudformation_cli_python_lib.exceptions.InvalidCredentials",
    "كلاودفورماتيون_كلي_بيثون_ليب_يكسيبتيونس_ينفاليد_نوع_كونفيجوراتيون": "cloudformation_cli_python_lib.exceptions.InvalidTypeConfiguration",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_أساس_ريساورك_هاندلير_ريكويست": "cloudformation_cli_python_lib.interface.BaseResourceHandlerRequest",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_أساس_موديل": "cloudformation_cli_python_lib.interface.BaseModel",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_أساس_هوك_هاندلير_ريكويست": "cloudformation_cli_python_lib.interface.BaseHookHandlerRequest",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_اكتيون": "cloudformation_cli_python_lib.interface.Action",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_بروجريس_يفينت": "cloudformation_cli_python_lib.interface.ProgressEvent",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_بروجريس_يفينت_فيليد": "cloudformation_cli_python_lib.interface.ProgressEvent.failed",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_ستاندارد_ونيت": "cloudformation_cli_python_lib.interface.StandardUnit",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_متري_أنواع": "cloudformation_cli_python_lib.interface.MetricTypes",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هاندلير_خطأ_كود": "cloudformation_cli_python_lib.interface.HandlerErrorCode",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون": "cloudformation_cli_python_lib.interface.HookAnnotation",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_ستاتوس": "cloudformation_cli_python_lib.interface.HookAnnotationStatus",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_سيفيريتي_ليفيل": "cloudformation_cli_python_lib.interface.HookAnnotationSeverityLevel",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_بروجريس_يفينت": "cloudformation_cli_python_lib.interface.HookProgressEvent",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_بروجريس_يفينت_فيليد": "cloudformation_cli_python_lib.interface.HookProgressEvent.failed",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ستاتوس": "cloudformation_cli_python_lib.interface.HookStatus",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_كونتيكست": "cloudformation_cli_python_lib.interface.HookContext",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ينفوكاتيون_بوينت": "cloudformation_cli_python_lib.interface.HookInvocationPoint",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_وبيراتيون_ستاتوس": "cloudformation_cli_python_lib.interface.OperationStatus",
}

CLOUDFORMATION_CLI_PYTHON_LIB_CONSTS = {
    "كلاودفورماتيون_كلي_بيثون_ليب_ميتريكس_متري_ناميسباك_ROOT": "cloudformation_cli_python_lib.metrics.METRIC_NAMESPACE_ROOT",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_HOOK_ريكويست_DATA_تارجيت_MODEL_FIELD_NAME": "cloudformation_cli_python_lib.utils.HOOK_REQUEST_DATA_TARGET_MODEL_FIELD_NAME",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_HOOK_ريموت_بيلود_RETRY_LIMIT": "cloudformation_cli_python_lib.utils.HOOK_REMOTE_PAYLOAD_RETRY_LIMIT",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_HOOK_ريموت_بيلود_RETRY_باكوف_عامل": "cloudformation_cli_python_lib.utils.HOOK_REMOTE_PAYLOAD_RETRY_BACKOFF_FACTOR",
    "كلاودفورماتيون_كلي_بيثون_ليب_وتيلس_HOOK_ريموت_بيلود_كونيكت_AND_READ_مهلة_ثوانٍ": "cloudformation_cli_python_lib.utils.HOOK_REMOTE_PAYLOAD_CONNECT_AND_READ_TIMEOUT_SECONDS",
    "كلاودفورماتيون_كلي_بيثون_ليب_يدينتيفير_وتيلس_HASH_طول": "cloudformation_cli_python_lib.identifier_utils.HASH_LENGTH",
    "كلاودفورماتيون_كلي_بيثون_ليب_يدينتيفير_وتيلس_MIN_بريفيريد_طول": "cloudformation_cli_python_lib.identifier_utils.MIN_PREFERRED_LENGTH",
    "كلاودفورماتيون_كلي_بيثون_ليب_يدينتيفير_وتيلس_MIN_فيسيكال_ريساورك_ID_طول": "cloudformation_cli_python_lib.identifier_utils.MIN_PHYSICAL_RESOURCE_ID_LENGTH",
    "كلاودفورماتيون_كلي_بيثون_ليب_يدينتيفير_وتيلس_STACK_ARN_باتيرن": "cloudformation_cli_python_lib.identifier_utils.STACK_ARN_PATTERN",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_اكتيون_LIST": "cloudformation_cli_python_lib.interface.Action.LIST",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_اكتيون_READ": "cloudformation_cli_python_lib.interface.Action.READ",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_اكتيون_إنشاء": "cloudformation_cli_python_lib.interface.Action.CREATE",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_اكتيون_احذف": "cloudformation_cli_python_lib.interface.Action.DELETE",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_اكتيون_حدّث": "cloudformation_cli_python_lib.interface.Action.UPDATE",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_ستاتوس_باسيد": "cloudformation_cli_python_lib.interface.HookAnnotationStatus.PASSED",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_ستاتوس_سكيبيد": "cloudformation_cli_python_lib.interface.HookAnnotationStatus.SKIPPED",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_ستاتوس_فيليد": "cloudformation_cli_python_lib.interface.HookAnnotationStatus.FAILED",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_سيفيريتي_ليفيل_HIGH": "cloudformation_cli_python_lib.interface.HookAnnotationSeverityLevel.HIGH",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_سيفيريتي_ليفيل_LOW": "cloudformation_cli_python_lib.interface.HookAnnotationSeverityLevel.LOW",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_سيفيريتي_ليفيل_كريتيكال": "cloudformation_cli_python_lib.interface.HookAnnotationSeverityLevel.CRITICAL",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_سيفيريتي_ليفيل_ميديوم": "cloudformation_cli_python_lib.interface.HookAnnotationSeverityLevel.MEDIUM",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_انوتاتيون_سيفيريتي_ليفيل_ينفورماتيونال": "cloudformation_cli_python_lib.interface.HookAnnotationSeverityLevel.INFORMATIONAL",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ستاتوس_IN_بروجريس": "cloudformation_cli_python_lib.interface.HookStatus.IN_PROGRESS",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ستاتوس_بيندينج": "cloudformation_cli_python_lib.interface.HookStatus.PENDING",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ستاتوس_تشانج_SET_سوكسيس_SKIP_STACK_HOOK": "cloudformation_cli_python_lib.interface.HookStatus.CHANGE_SET_SUCCESS_SKIP_STACK_HOOK",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ستاتوس_سوكسيس": "cloudformation_cli_python_lib.interface.HookStatus.SUCCESS",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ستاتوس_فيليد": "cloudformation_cli_python_lib.interface.HookStatus.FAILED",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ينفوكاتيون_بوينت_إنشاء_PRE_بروفيسيون": "cloudformation_cli_python_lib.interface.HookInvocationPoint.CREATE_PRE_PROVISION",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ينفوكاتيون_بوينت_احذف_PRE_بروفيسيون": "cloudformation_cli_python_lib.interface.HookInvocationPoint.DELETE_PRE_PROVISION",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_هوك_ينفوكاتيون_بوينت_حدّث_PRE_بروفيسيون": "cloudformation_cli_python_lib.interface.HookInvocationPoint.UPDATE_PRE_PROVISION",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_وبيراتيون_ستاتوس_IN_بروجريس": "cloudformation_cli_python_lib.interface.OperationStatus.IN_PROGRESS",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_وبيراتيون_ستاتوس_بيندينج": "cloudformation_cli_python_lib.interface.OperationStatus.PENDING",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_وبيراتيون_ستاتوس_تشانج_SET_سوكسيس_SKIP_STACK_HOOK": "cloudformation_cli_python_lib.interface.OperationStatus.CHANGE_SET_SUCCESS_SKIP_STACK_HOOK",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_وبيراتيون_ستاتوس_سوكسيس": "cloudformation_cli_python_lib.interface.OperationStatus.SUCCESS",
    "كلاودفورماتيون_كلي_بيثون_ليب_ينتيرفاك_وبيراتيون_ستاتوس_فيليد": "cloudformation_cli_python_lib.interface.OperationStatus.FAILED",
}

IMPORT_MODULES = ['cloudformation_cli_python_lib', 'cloudformation_cli_python_lib.boto3_proxy', 'cloudformation_cli_python_lib.exceptions', 'cloudformation_cli_python_lib.hook', 'cloudformation_cli_python_lib.identifier_utils', 'cloudformation_cli_python_lib.interface', 'cloudformation_cli_python_lib.log_delivery', 'cloudformation_cli_python_lib.metrics', 'cloudformation_cli_python_lib.recast', 'cloudformation_cli_python_lib.resource', 'cloudformation_cli_python_lib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cloudformation_cli_python_lib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLOUDFORMATION_CLI_PYTHON_LIB_HELP = [
    "# cloudformation_cli_python_lib - مكتبة cloudformation_cli_python_lib للغة APL",
]

_CLOUDFORMATION_CLI_PYTHON_LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cloudformation_cli_python_lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLOUDFORMATION_CLI_PYTHON_LIB_CONSTS:
        return CLOUDFORMATION_CLI_PYTHON_LIB_CONSTS[word]
    if word in CLOUDFORMATION_CLI_PYTHON_LIB_FUNCS:
        return CLOUDFORMATION_CLI_PYTHON_LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLOUDFORMATION_CLI_PYTHON_LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLOUDFORMATION_CLI_PYTHON_LIB_TOKEN.sub(_cloudformation_cli_python_lib_replace, text)
