Name:           varlink-http-bridge
Version:        0.1.0
Release:        1
Summary:        Remote HTTP bridge for varlink services.

License:        LGPL-2.1
URL:            https://github.com/systemd/varlink-http-bridge
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
# Use rust-sshauth 0.1.2 with hardware key support backported from oxidecomputer/sshauth#8.
# Backport https://github.com/systemd/varlink-http-bridge/commit/495a1897a9617c9e59a590786302dcf17e323e32
# Require 0.7.3 for From<OwnedFd> since Fedora builds without Cargo.lock.
Patch0:         %{name}-fix-metadata.diff

BuildRequires:  cargo-rpm-macros
BuildRequires:  /usr/bin/ssh-keygen

%description
Remote HTTP bridge for varlink services.

%prep
%autosetup -p1
%cargo_prep

%generate_buildrequires
%cargo_generate_buildrequires -t

%build
%cargo_build
%{cargo_license_summary}
%{cargo_license} > LICENSE.dependencies

%install
install -Dpm 0755 -t %{buildroot}%{_bindir} \
    target/rpm/varlink-httpd \
    target/rpm/varlinkctl-http \
    target/rpm/varlink-relayd

%check
%cargo_test

%files
%license LICENSE
%license LICENSE.dependencies

%doc README.md

%{_bindir}/varlink-httpd
%{_bindir}/varlinkctl-http
%{_bindir}/varlink-relayd


%changelog
%autochangelog
