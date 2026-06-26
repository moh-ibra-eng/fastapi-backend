import sys

sys.path.append("opslens-ai")

from collectors.kubernetes_collector import collect
from collectors.logs_collector import collect_logs
from collectors.metrics_collector import collect_metrics
from collectors.ansible_collector import collect_ansible

from detectors.kubernetes_detectors import detect
from detectors.logs_detectors import detect_logs

from feature_builder import FeatureBuilder

def run_karim_pipeline(namespace="default"):

    data = collect(namespace)

    signals = detect(data)

    logs = collect_logs(namespace)

    logs_signals = detect_logs(logs)

    metrics = collect_metrics(namespace)

    ansible_data = collect_ansible()

    builder = FeatureBuilder()

    final_dataset = builder.build_features(
        k8s_data=signals,
        logs_data=None,
        log_signals=logs_signals,
        metrics_data=metrics,
        ansible_data=ansible_data
    )

    return final_dataset