%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: kafka_exporter
Version: 1.12.0
Release: 1%{?dist}
Summary: Prometheus exporter for Kafka metrics
License: ASL 2.0
URL:     https://github.com/danielqsj/kafka_exporter

Source0: https://github.com/danielqsj/kafka_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Kafka exporter for Prometheus.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Dec 12 2026 Ivan Garcia <igarcia@cloudox.org> - 1.12.0-1
- Update to 1.12.0
- Batch offset queries by leader broker instead of sending a separate request for every partition; refresh metadata and retry failed partitions when leaders move. #552
- Log the consumer-group broker list at debug level instead of info level. #548
- [BUGFIX] Open brokers before listing their consumer groups, so groups coordinated by previously unused brokers are no longer omitted. #556
- [BUGFIX] Stop walking a deleted topic's remaining partitions in consumer-group lag collection. #546
- [BUGFIX] Reject a Kafka TLS CA file that contains no PEM certificates; exporter initialization now fails instead of accepting an empty certificate pool. #550
- [BUGFIX] Preserve additional `=` characters in `--kafka.labels` values. #551
- [SECURITY] Build with Go 1.27.4 and upgrade golang.org/x/net to v0.62.0. #557
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.11.0-2
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.11.0-1
- Update to 1.11.0
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Fix startup panic when metrics use the root path #534
- Upgrade Sarama to v1.61.0 #535
- Do not include unavailable consumer offsets in current_offset_sum #520
- Add support for SASL_USER_USERNAME environment variable #527
- Allow for arbitrary annotations in the pod template #419
- Use ConsumerGroupDescribe for KIP-848 groups #537
- Bump golangci-lint to v2.14.0 #540
- Stop walking a topic once Kafka reports it deleted #538
- Treat an empty sasl.mechanism as PLAIN #541
- Upgrade dependencies #544
* Tue Sep 22 2026 Ivan Garcia <igarcia@cloudox.org> - 1.10.0-1
- Bump version to 1.10.0
* Mon Apr 13 2026 Ivan Garcia <igarcia@cloudox.org> - 1.9.0-1
- Initial packaging for the 1.9.0 branch
