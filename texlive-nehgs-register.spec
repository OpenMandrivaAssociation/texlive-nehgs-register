%global tl_name nehgs-register
%global tl_revision 79938
%global tl_version 1.1

Name:		texlive-%{tl_name}
Epoch:		1
Version:	%{tl_version}
Release:	%{tl_revision}.1
Summary:	NEHGS-style genealogical register typesetting for LaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/nehgs-register
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nehgs-register.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nehgs-register.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nehgs-register.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{version}

%description
A LaTeX package for typesetting genealogical registers in the style of
the New England Historic Genealogical Society (NEHGS) Register System.
It supports key-value person definitions with vital records, automatic
generation numbering, NGSQ-compatible numbering, multiple marriages,
gender-aware pronouns, approximate date qualifiers, source citations,
validation, and cross-referenced child listings.

