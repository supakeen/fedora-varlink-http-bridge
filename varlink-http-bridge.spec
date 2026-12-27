Name:           varlink-http-bridge
Version:        0.1.0
Release:        1
Summary:        Remote HTTP bridge for varlink services.

License:        LGPL-2.1
URL:            https://github.com/systemd/varlink-http-bridge
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  cargo-rpm-macros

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
install -Dpm 0755 target/rpm/varlink-http-bridge -t %{buildroot}%{_bindir}

%check
%cargo_test

%files
%license LICENSE
%license LICENSE.dependencies

%doc README.md

%{_bindir}/varlink-http-bridge


%changelog
%autochangelog
