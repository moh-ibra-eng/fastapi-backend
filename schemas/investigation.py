from collectors.kubernetes_collector import collect
from collectors.logs_collector import collect_logs
from collectors.metrics_collector import collect_metrics
from collectors.ansible_collector import collect_ansible

from detectors.kubernetes_detectors import detect
from detectors.logs_detectors import detect_logs
from detectors.ansible_detectors import detect_ansible

from feature_builder import FeatureBuilder


def run_investigation(environment: str):

    namespace = "default"

    # 1. Kubernetes Collection
    k8s_data = collect(namespace)

    # 2. Kubernetes Detection
    k8s_signals = detect(k8s_data)

    # 3. Logs Collection
    logs = collect_logs(namespace)

    # 4. Logs Detection
    logs_signals = detect_logs(logs)

    # 5. Metrics Collection
    metrics = collect_metrics(namespace)

    # 6. Ansible Collection
    ansible_data = collect_ansible()

    # 7. Ansible Detection
    ansible_signals = detect_ansible(ansible_data)

    # 8. Feature Builder
    builder = FeatureBuilder()

    final_dataset = builder.build_features(
        k8s_data=k8s_signals,
        logs_data=None,
        log_signals=logs_signals,
        metrics_data=metrics,
        ansible_data=ansible_data
    )

    return {
        "status": "success",
        "environment": environment,
        "k8s_signals": k8s_signals,
        "logs_signals": logs_signals,
        "ansible_signals": ansible_signals,
        "dataset": final_dataset
    }