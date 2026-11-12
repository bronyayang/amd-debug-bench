# ROCm/rocBLAS: unpruned collection

All rows are retained for later review. Collection is not technical validation.

| Record | State | Evidence | Title |
|---|---|---|---|
| [pull_request #31](https://github.com/ROCm/rocBLAS/pull/31) | merged | patch not collected | fix for sgemm batch strides |
| [pull_request #36](https://github.com/ROCm/rocBLAS/pull/36) | merged | patch not collected | trivial: fix typo, cleaning testing files |
| [pull_request #38](https://github.com/ROCm/rocBLAS/pull/38) | merged | patch not collected | fix bugs in trtri |
| [pull_request #43](https://github.com/ROCm/rocBLAS/pull/43) | merged | patch not collected | fix bugs in cmakefiles when diabling build_with_cobalt; enable rocbla… |
| [pull_request #49](https://github.com/ROCm/rocBLAS/pull/49) | merged | patch not collected | add debug info and fix arguments check in gemm.cpp |
| [pull_request #53](https://github.com/ROCm/rocBLAS/pull/53) | merged | patch not collected | Editing README file to add strided batched API |
| [pull_request #56](https://github.com/ROCm/rocBLAS/pull/56) | merged | patch not collected | fix bugs in gemm test and unify the indentation |
| [pull_request #58](https://github.com/ROCm/rocBLAS/pull/58) | merged | patch not collected | fixing Tensile problemNotSupported bug |
| [pull_request #63](https://github.com/ROCm/rocBLAS/pull/63) | merged | patch not collected | fix the bug in benchmarking building |
| [pull_request #65](https://github.com/ROCm/rocBLAS/pull/65) | merged | patch not collected | fix a serious bug in gemm.cpp : mixing number of rows & columns |
| [pull_request #74](https://github.com/ROCm/rocBLAS/pull/74) | merged | patch not collected | gemm & trsm bug fixes |
| [pull_request #75](https://github.com/ROCm/rocBLAS/pull/75) | merged | patch not collected | fix the bug in trsm  |
| [pull_request #76](https://github.com/ROCm/rocBLAS/pull/76) | merged | patch not collected | fix typo in rocblas_types and bug in client |
| [pull_request #81](https://github.com/ROCm/rocBLAS/pull/81) | merged | patch not collected | updating Tensile configs to remove bugs (ThreadTileEdge=8) and benchm… |
| [pull_request #83](https://github.com/ROCm/rocBLAS/pull/83) | merged | patch not collected | Fix variable executable post-fix naming |
| [pull_request #84](https://github.com/ROCm/rocBLAS/pull/84) | merged | patch not collected | fix the bug prevent compiling with tensile v2: fix a bug in trsm test… |
| [pull_request #107](https://github.com/ROCm/rocBLAS/pull/107) | merged | patch not collected | cmake install fixes |
| [pull_request #111](https://github.com/ROCm/rocBLAS/pull/111) | merged | patch not collected | Fix for compiler flags |
| [pull_request #125](https://github.com/ROCm/rocBLAS/pull/125) | merged | patch not collected | add gemm NaN and bad-arg tests |
| [pull_request #130](https://github.com/ROCm/rocBLAS/pull/130) | merged | patch not collected | using new Tensile v3.0.4 which has NaN fix |
| [pull_request #157](https://github.com/ROCm/rocBLAS/pull/157) | merged | patch not collected | targets Tensile v3.3.3 which fixes thread safety and assembly kernels… |
| [pull_request #158](https://github.com/ROCm/rocBLAS/pull/158) | merged | patch not collected | targets Tensile v3.3.4 which fixes assembly kernels and thread safety… |
| [pull_request #161](https://github.com/ROCm/rocBLAS/pull/161) | closed | patch not collected | bump develop branch version for assembly thread safety fix |
| [pull_request #165](https://github.com/ROCm/rocBLAS/pull/165) | merged | patch not collected | updating to Tensile 3.3.5 and updating configs to fix M<4 bug |
| [pull_request #171](https://github.com/ROCm/rocBLAS/pull/171) | merged | patch not collected | fix __global__ function rocblas_fmadd_half2 to return void |
| [pull_request #176](https://github.com/ROCm/rocBLAS/pull/176) | merged | patch not collected | to use Tensile v3.3.7 with v_add_i32->u32 fix for gfx803 |
| [pull_request #180](https://github.com/ROCm/rocBLAS/pull/180) | merged | patch not collected | Fixing packaging install path |
| [pull_request #183](https://github.com/ROCm/rocBLAS/pull/183) | merged | patch not collected | fix rocblas-version.h.in |
| [pull_request #194](https://github.com/ROCm/rocBLAS/pull/194) | merged | patch not collected | pull Tensile 3.5.1 with race condition fix |
| [pull_request #197](https://github.com/ROCm/rocBLAS/pull/197) | merged | patch not collected | Add status log to fix download error for tensil |
| [pull_request #200](https://github.com/ROCm/rocBLAS/pull/200) | merged | patch not collected | fix build error |
| [pull_request #204](https://github.com/ROCm/rocBLAS/pull/204) | merged | patch not collected | fix install dir for dependencies |
| [pull_request #220](https://github.com/ROCm/rocBLAS/pull/220) | merged | patch not collected | fix the bug in blas1 when size is > 1024*1024 |
| [pull_request #230](https://github.com/ROCm/rocBLAS/pull/230) | merged | patch not collected | fix calculated us (micro seconds) |
| [pull_request #260](https://github.com/ROCm/rocBLAS/pull/260) | merged | patch not collected | format fix |
| [pull_request #269](https://github.com/ROCm/rocBLAS/pull/269) | merged | patch not collected | rocblas_strided_batched tests correction for stride_a==0 |
| [pull_request #270](https://github.com/ROCm/rocBLAS/pull/270) | merged | patch not collected | refactor name change from bsX to stride_X |
| [pull_request #273](https://github.com/ROCm/rocBLAS/pull/273) | merged | patch not collected | add arg parsing to example-sgemm-strided-batched |
| [pull_request #274](https://github.com/ROCm/rocBLAS/pull/274) | merged | patch not collected | fixing large ldb bug in trsm copy |
| [pull_request #278](https://github.com/ROCm/rocBLAS/pull/278) | merged | patch not collected | known_bug rocblas-test for stride_a = 0 |
| [pull_request #285](https://github.com/ROCm/rocBLAS/pull/285) | merged | patch not collected | fixing bugs found in trsm unit tests |
| [pull_request #287](https://github.com/ROCm/rocBLAS/pull/287) | merged | patch not collected | fix memory error bug in checkin trsm tests |
| [pull_request #290](https://github.com/ROCm/rocBLAS/pull/290) | merged | patch not collected | more fixes to adjust offsets |
| [pull_request #295](https://github.com/ROCm/rocBLAS/pull/295) | merged | patch not collected | fixing memory leak bug in auxiliary functions exposed by PR293 |
| [pull_request #304](https://github.com/ROCm/rocBLAS/pull/304) | merged | patch not collected | gfx9 half precision support; fix for dgemm memory access fault |
| [pull_request #315](https://github.com/ROCm/rocBLAS/pull/315) | merged | patch not collected | change known_bug tests to checkin |
| [issue #340](https://github.com/ROCm/rocBLAS/issues/340) | closed | discussion | rocblas_hgemm gives incorrect results |
| [pull_request #348](https://github.com/ROCm/rocBLAS/pull/348) | merged | patch not collected | fix rocblas-bench for half gemm |
| [pull_request #350](https://github.com/ROCm/rocBLAS/pull/350) | merged | patch not collected | re-trained HGEMM hip_lite and asm_full to match Tensile bug fixes |
| [pull_request #351](https://github.com/ROCm/rocBLAS/pull/351) | merged | patch not collected | VW=1 for hpa_hgemm to remove known bug |
| [pull_request #352](https://github.com/ROCm/rocBLAS/pull/352) | merged | patch not collected | known bugs removed by rocBLAS PR#350 |
| [pull_request #353](https://github.com/ROCm/rocBLAS/pull/353) | merged | patch not collected | add fixed_bug test for SWDEV-163346 |
| [pull_request #356](https://github.com/ROCm/rocBLAS/pull/356) | merged | patch not collected | re-trained gfx906 HGEMM asm_full to match Tensile bug fixes |
| [pull_request #360](https://github.com/ROCm/rocBLAS/pull/360) | merged | patch not collected | gemm_strided_batched rocblas-bench bug fixes |
| [pull_request #361](https://github.com/ROCm/rocBLAS/pull/361) | closed | patch not collected | Fix the incorrect chunking in CALL_TENSILE of gemm.cpp |
| [pull_request #366](https://github.com/ROCm/rocBLAS/pull/366) | merged | patch not collected | Fix incorrect chunking in CALL_TENSILE of gemm.cpp |
| [pull_request #369](https://github.com/ROCm/rocBLAS/pull/369) | merged | patch not collected | cmake fix to properly list rocblas library in $ROCBLAS_LIBRARIES env … |
| [pull_request #371](https://github.com/ROCm/rocBLAS/pull/371) | merged | patch not collected | Revert "Fix incorrect chunking in CALL_TENSILE of gemm.cpp" |
| [pull_request #381](https://github.com/ROCm/rocBLAS/pull/381) | merged | patch not collected | move known_bug to nightly |
| [pull_request #387](https://github.com/ROCm/rocBLAS/pull/387) | merged | patch not collected | fix rocblas_bench for rocblas_gemm_ex and rocblas_strided_batched_ex |
| [pull_request #389](https://github.com/ROCm/rocBLAS/pull/389) | closed | patch not collected | fix for case sensitive cmake to find HIP dependency |
| [pull_request #394](https://github.com/ROCm/rocBLAS/pull/394) | merged | patch not collected | testing_gemm{,*_ex} bug fixes |
| [pull_request #407](https://github.com/ROCm/rocBLAS/pull/407) | merged | patch not collected | Fix half-precision tests and GEMV argument-checking |
| [pull_request #411](https://github.com/ROCm/rocBLAS/pull/411) | merged | patch not collected | Add known bugs for the new Tensile code |
| [pull_request #417](https://github.com/ROCm/rocBLAS/pull/417) | merged | patch not collected | Fixing an allocation issue with cblas reference call for INT8 |
| [pull_request #421](https://github.com/ROCm/rocBLAS/pull/421) | merged | patch not collected | Fix HIP package directory for HIP/VDI runtime |
| [pull_request #422](https://github.com/ROCm/rocBLAS/pull/422) | merged | patch not collected | Fix packInt8 index overflow from PR420 |
| [pull_request #438](https://github.com/ROCm/rocBLAS/pull/438) | merged | patch not collected | ROCM2.0 fix: half2 to rocblas_half2 |
| [pull_request #443](https://github.com/ROCm/rocBLAS/pull/443) | merged | patch not collected | fix merge of known_bugs.yaml |
| [pull_request #444](https://github.com/ROCm/rocBLAS/pull/444) | merged | patch not collected | Add profile logging, refactor rocBLAS, and fix TRSV, IAMIN (net -1164 LoC) |
| [pull_request #447](https://github.com/ROCm/rocBLAS/pull/447) | merged | patch not collected | uppdates to vega20 logic files to fix regressions related to resnet50 |
| [issue #457](https://github.com/ROCm/rocBLAS/issues/457) | closed | discussion | regression due to __shared__ variable for hip-clang |
| [pull_request #462](https://github.com/ROCm/rocBLAS/pull/462) | merged | patch not collected | Fix regression in PR#458 caused by change in Arguments data structure |
| [pull_request #463](https://github.com/ROCm/rocBLAS/pull/463) | closed | patch not collected | fixing jenkins build order for gfx906 |
| [pull_request #464](https://github.com/ROCm/rocBLAS/pull/464) | merged | patch not collected | fix for 96 test failures |
| [pull_request #472](https://github.com/ROCm/rocBLAS/pull/472) | merged | patch not collected | Fix compilation of IAMAX, IAMIN |
| [pull_request #474](https://github.com/ROCm/rocBLAS/pull/474) | merged | patch not collected | Fix TRSV compilation |
| [pull_request #475](https://github.com/ROCm/rocBLAS/pull/475) | merged | patch not collected | fix version number |
| [pull_request #477](https://github.com/ROCm/rocBLAS/pull/477) | merged | patch not collected | fix for 9 known bugs |
| [pull_request #489](https://github.com/ROCm/rocBLAS/pull/489) | merged | patch not collected | fix for precision specifiers |
| [issue #499](https://github.com/ROCm/rocBLAS/issues/499) | closed | discussion | Fix build when python3 is default |
| [pull_request #508](https://github.com/ROCm/rocBLAS/pull/508) | merged | patch not collected | fix for bug swdev-180337. can not build with ROCm2.2 RC1. |
| [pull_request #527](https://github.com/ROCm/rocBLAS/pull/527) | merged | patch not collected | LDD Stride Support |
| [pull_request #531](https://github.com/ROCm/rocBLAS/pull/531) | merged | patch not collected | fix typo |
| [pull_request #538](https://github.com/ROCm/rocBLAS/pull/538) | merged | patch not collected | avoid NaN propagation in gemv when beta==0 |
| [pull_request #539](https://github.com/ROCm/rocBLAS/pull/539) | merged | patch not collected | Add NaN tests to GEMV and GEMM* |
| [pull_request #540](https://github.com/ROCm/rocBLAS/pull/540) | merged | patch not collected | Fix Python 3 YAML dependency |
| [pull_request #543](https://github.com/ROCm/rocBLAS/pull/543) | merged | patch not collected | Fix dependency on python3*-PyYAML on CentOS/Fedora/RHEL |
| [pull_request #545](https://github.com/ROCm/rocBLAS/pull/545) | merged | patch not collected | Fix dependency on python3*-PyYAML on CentOS/Fedora/RHEL (#543) |
| [pull_request #549](https://github.com/ROCm/rocBLAS/pull/549) | closed | patch not collected | Fix use of variable templates in header |
| [pull_request #555](https://github.com/ROCm/rocBLAS/pull/555) | merged | patch not collected | Simplify and fix error handling of version string function |
| [pull_request #560](https://github.com/ROCm/rocBLAS/pull/560) | merged | patch not collected | Fixing Vega10 Trsm Regression |
| [pull_request #569](https://github.com/ROCm/rocBLAS/pull/569) | merged | patch not collected | fix pointer declaration in bfloat16 sample |
| [pull_request #580](https://github.com/ROCm/rocBLAS/pull/580) | merged | patch not collected | Fixing spelling of indices from indicies |
| [pull_request #612](https://github.com/ROCm/rocBLAS/pull/612) | merged | patch not collected | Fix allocator bug; add one-time warning messages about degraded performance |
| [pull_request #615](https://github.com/ROCm/rocBLAS/pull/615) | merged | patch not collected | Fix typo and simplify compatibility logic in rocblas_bfloat16.h; parallelize header file checking |
| [pull_request #618](https://github.com/ROCm/rocBLAS/pull/618) | merged | patch not collected | fix garbled compile output by reverting header_compilation_tests.sh |
| [pull_request #620](https://github.com/ROCm/rocBLAS/pull/620) | merged | patch not collected | Remove \0s from xargs input, to avoid corrupted characters |
| [pull_request #648](https://github.com/ROCm/rocBLAS/pull/648) | merged | patch not collected | ROCm2.8 hot fix: pull fixed Tensile |
| [pull_request #652](https://github.com/ROCm/rocBLAS/pull/652) | merged | patch not collected | ROCm2.8 hot_fix: add tuned logic files for resnet and inception sizes |
| [pull_request #669](https://github.com/ROCm/rocBLAS/pull/669) | merged | patch not collected | Trying to fix permissions issues (master-hip-clang) |
| [pull_request #670](https://github.com/ROCm/rocBLAS/pull/670) | closed | patch not collected | Fix path issue in header compilation headers |
| [pull_request #674](https://github.com/ROCm/rocBLAS/pull/674) | merged | patch not collected | Addition of ger batched and strided batched functions |
| [pull_request #678](https://github.com/ROCm/rocBLAS/pull/678) | merged | patch not collected | Fix rocblas_bfloat16 conversions and add a __device__ __host__ rocblas_abs() function |
| [pull_request #681](https://github.com/ROCm/rocBLAS/pull/681) | merged | patch not collected | Fix header file checks to not depend on hardcoded paths |
| [pull_request #682](https://github.com/ROCm/rocBLAS/pull/682) | merged | patch not collected | Fixing the install script to throw errors correctly. |
| [issue #685](https://github.com/ROCm/rocBLAS/issues/685) | closed | discussion | race condition of device_matrix_copy() and device_strided_batched_matrix_copy() |
| [pull_request #696](https://github.com/ROCm/rocBLAS/pull/696) | merged | patch not collected | Torrezuk batched and strided nrm2 and asum |
| [pull_request #697](https://github.com/ROCm/rocBLAS/pull/697) | merged | patch not collected | Fixing timeout for rocBLAS |
| [pull_request #700](https://github.com/ROCm/rocBLAS/pull/700) | merged | patch not collected | set clang include directory, fix for centos build error |
| [pull_request #701](https://github.com/ROCm/rocBLAS/pull/701) | merged | patch not collected | hot fix to restore loading of DGEMM replacement kernels |
| [pull_request #706](https://github.com/ROCm/rocBLAS/pull/706) | merged | patch not collected | change to typdef for rocblas_stride from typedef for rocblas_long |
| [pull_request #709](https://github.com/ROCm/rocBLAS/pull/709) | merged | patch not collected | fix nightly tests nrm2 and asum |
| [pull_request #711](https://github.com/ROCm/rocBLAS/pull/711) | merged | patch not collected | Adding Workaround flag for fortran bug |
| [pull_request #714](https://github.com/ROCm/rocBLAS/pull/714) | merged | patch not collected | fix batch tests edge cases for nrm2,asum |
| [pull_request #716](https://github.com/ROCm/rocBLAS/pull/716) | merged | patch not collected | Add known bugs for BF16 cases |
| [pull_request #720](https://github.com/ROCm/rocBLAS/pull/720) | closed | patch not collected | IAMAX / IAMIN (batched/strided batched) |
| [pull_request #732](https://github.com/ROCm/rocBLAS/pull/732) | merged | patch not collected | fix centos/redhat include order |
| [pull_request #741](https://github.com/ROCm/rocBLAS/pull/741) | merged | patch not collected | Fixing SLES tests LD_LIBRARY_PATH and refactoring tests |
| [pull_request #746](https://github.com/ROCm/rocBLAS/pull/746) | merged | patch not collected | fixes for ROCm 2.10 |
| [pull_request #747](https://github.com/ROCm/rocBLAS/pull/747) | merged | patch not collected | Changing Gemv stride type |
| [pull_request #751](https://github.com/ROCm/rocBLAS/pull/751) | merged | patch not collected | Fix build for hipclang |
| [pull_request #760](https://github.com/ROCm/rocBLAS/pull/760) | merged | patch not collected | fix clang formatting |
| [pull_request #762](https://github.com/ROCm/rocBLAS/pull/762) | merged | patch not collected | Use near check for all rot* tests, fixes test run when built with hipcc |
| [pull_request #772](https://github.com/ROCm/rocBLAS/pull/772) | merged | patch not collected | Add rocblas_status_to_string() to public API, fix compiler warnings, rename _ex functions properly |
| [pull_request #776](https://github.com/ROCm/rocBLAS/pull/776) | merged | patch not collected | batched and strided batched version of iamax iamin |
| [pull_request #780](https://github.com/ROCm/rocBLAS/pull/780) | merged | patch not collected | Adding scalar strides to gemv |
| [pull_request #788](https://github.com/ROCm/rocBLAS/pull/788) | merged | patch not collected | Strided batched axpy |
| [issue #793](https://github.com/ROCm/rocBLAS/issues/793) | closed | discussion | BUG: A sgemm case triggers memory page fault on gfx906 |
| [pull_request #796](https://github.com/ROCm/rocBLAS/pull/796) | merged | patch not collected | Fixing flop count for gemv and trsm |
| [pull_request #800](https://github.com/ROCm/rocBLAS/pull/800) | merged | patch not collected | Trying to fix sles errors |
| [pull_request #806](https://github.com/ROCm/rocBLAS/pull/806) | merged | patch not collected | Dot batched fixes for host memory  |
| [pull_request #812](https://github.com/ROCm/rocBLAS/pull/812) | merged | patch not collected | Fix uninitialized variables and order of initializer lists |
| [pull_request #814](https://github.com/ROCm/rocBLAS/pull/814) | merged | patch not collected | Update Tensile tag to pick up HPA fix |
| [pull_request #820](https://github.com/ROCm/rocBLAS/pull/820) | merged | patch not collected | Fix for SWDEV-210362 |
| [pull_request #846](https://github.com/ROCm/rocBLAS/pull/846) | merged | patch not collected | fixing gemm_ex logic to avoid copies |
| [pull_request #848](https://github.com/ROCm/rocBLAS/pull/848) | merged | patch not collected | SWDEV-213288 Potential Fix |
| [pull_request #849](https://github.com/ROCm/rocBLAS/pull/849) | merged | patch not collected | fixing gemm_ex logic to avoid copies |
| [pull_request #854](https://github.com/ROCm/rocBLAS/pull/854) | merged | patch not collected | Tbmv fix |
| [pull_request #857](https://github.com/ROCm/rocBLAS/pull/857) | merged | patch not collected | BLAS level 2 trmv routines (non batched, batched, strided batched) |
| [pull_request #862](https://github.com/ROCm/rocBLAS/pull/862) | closed | patch not collected | Initial fix for logging multuthreaded corruption |
| [pull_request #868](https://github.com/ROCm/rocBLAS/pull/868) | merged | patch not collected | Catch signals as failures in rocblas-test, print out Tensile client version, fix HPA in new Tensile client |
| [pull_request #878](https://github.com/ROCm/rocBLAS/pull/878) | merged | patch not collected | Fix Usage of _Float16 to clang 9 or later |
| [pull_request #880](https://github.com/ROCm/rocBLAS/pull/880) | merged | patch not collected | Fix Usage of _Float16 to clang 9 or later (#878) |
| [pull_request #885](https://github.com/ROCm/rocBLAS/pull/885) | closed | patch not collected | Fix hip-clang header compilation tests |
| [pull_request #896](https://github.com/ROCm/rocBLAS/pull/896) | merged | patch not collected | merge from master-hipclang; fix pre-commit with one from develop |
| [pull_request #901](https://github.com/ROCm/rocBLAS/pull/901) | merged | patch not collected | Fix handling of files |
| [pull_request #902](https://github.com/ROCm/rocBLAS/pull/902) | closed | patch not collected | New client fixes |
| [pull_request #906](https://github.com/ROCm/rocBLAS/pull/906) | merged | patch not collected | Fix abs(0,0) to return 0 instead of NaN |
| [pull_request #926](https://github.com/ROCm/rocBLAS/pull/926) | closed | patch not collected | (WIP) Trying to fix CentOS client compilation errors for hip-clang: |
| [pull_request #927](https://github.com/ROCm/rocBLAS/pull/927) | merged | patch not collected | Fix CentOS compilation errors for hip-clang |
| [pull_request #945](https://github.com/ROCm/rocBLAS/pull/945) | merged | patch not collected | Apply hip-clang compilation fixes to develop branch |
| [pull_request #949](https://github.com/ROCm/rocBLAS/pull/949) | merged | patch not collected | Some more hip-clang CMake fixes |
| [pull_request #950](https://github.com/ROCm/rocBLAS/pull/950) | merged | patch not collected | Some more hip-clang CMake fixes (#949) |
| [pull_request #962](https://github.com/ROCm/rocBLAS/pull/962) | merged | patch not collected | Updating rocblas_template.yaml and other logging fixes. |
| [pull_request #964](https://github.com/ROCm/rocBLAS/pull/964) | merged | patch not collected | Removing large stride_scale for large hpr tests. |
| [pull_request #968](https://github.com/ROCm/rocBLAS/pull/968) | closed | patch not collected | Update tensile tag to include atomicAdd fix |
| [pull_request #985](https://github.com/ROCm/rocBLAS/pull/985) | merged | patch not collected | Update tensile tag to include new Tensile client kernel sorting fix |
| [pull_request #992](https://github.com/ROCm/rocBLAS/pull/992) | merged | patch not collected | Fix use-version flag |
| [issue #1005](https://github.com/ROCm/rocBLAS/issues/1005) | closed | discussion | Stack overflow in rocblas_*gemm_batched |
| [pull_request #1019](https://github.com/ROCm/rocBLAS/pull/1019) | merged | patch not collected | Fix skipping tests |
| [pull_request #1039](https://github.com/ROCm/rocBLAS/pull/1039) | merged | patch not collected | doxygen doc fixes |
| [pull_request #1055](https://github.com/ROCm/rocBLAS/pull/1055) | merged | patch not collected | Fix known_bug_platforms |
| [pull_request #1062](https://github.com/ROCm/rocBLAS/pull/1062) | closed | patch not collected | Allow arbitrary row/column strides in GEMM |
| [pull_request #1066](https://github.com/ROCm/rocBLAS/pull/1066) | merged | patch not collected | hipclang fixes. |
| [pull_request #1069](https://github.com/ROCm/rocBLAS/pull/1069) | merged | patch not collected | FIxing tbmv testing. |
| [pull_request #1074](https://github.com/ROCm/rocBLAS/pull/1074) | merged | patch not collected | fix permissions issue |
| [pull_request #1075](https://github.com/ROCm/rocBLAS/pull/1075) | merged | patch not collected | Update tensile tag to fix permissions issue |
| [pull_request #1076](https://github.com/ROCm/rocBLAS/pull/1076) | merged | patch not collected | Update tensile tag to include permissions fix  |
| [pull_request #1078](https://github.com/ROCm/rocBLAS/pull/1078) | merged | patch not collected | Virtual env fix |
| [pull_request #1079](https://github.com/ROCm/rocBLAS/pull/1079) | merged | patch not collected | Vega20 logic yaml for strided batched zgemm |
| [pull_request #1093](https://github.com/ROCm/rocBLAS/pull/1093) | merged | patch not collected | Cleanup source, fix venv |
| [pull_request #1100](https://github.com/ROCm/rocBLAS/pull/1100) | merged | patch not collected | Add alarm to tests to detect hangs; reduce memory leaks in tests; improve rocblas_abort implementation; make sigsetjmp code conformant; add comments |
| [pull_request #1108](https://github.com/ROCm/rocBLAS/pull/1108) | closed | patch not collected | Update tensile_tag to fix AssertStrideEqual error |
| [pull_request #1110](https://github.com/ROCm/rocBLAS/pull/1110) | merged | patch not collected | Fix trivial off-by-1 error (1 too small) |
| [pull_request #1115](https://github.com/ROCm/rocBLAS/pull/1115) | merged | patch not collected | Batched memcheck fixes |
| [pull_request #1128](https://github.com/ROCm/rocBLAS/pull/1128) | merged | patch not collected | Rot fixes |
| [pull_request #1130](https://github.com/ROCm/rocBLAS/pull/1130) | merged | patch not collected | fix argv list parsing |
| [pull_request #1133](https://github.com/ROCm/rocBLAS/pull/1133) | merged | patch not collected | Batched memcheck fixes (#1115) |
| [pull_request #1134](https://github.com/ROCm/rocBLAS/pull/1134) | merged | patch not collected | Batched memcheck fixes (#1115) |
| [pull_request #1135](https://github.com/ROCm/rocBLAS/pull/1135) | merged | patch not collected | fix potential read out of bounds |
| [pull_request #1136](https://github.com/ROCm/rocBLAS/pull/1136) | merged | patch not collected | cherry-picks ger fix |
| [pull_request #1158](https://github.com/ROCm/rocBLAS/pull/1158) | closed | patch not collected | Fix a bug of setting stride_c |
| [issue #1160](https://github.com/ROCm/rocBLAS/issues/1160) | closed | discussion | Bug in dgmm |
| [pull_request #1161](https://github.com/ROCm/rocBLAS/pull/1161) | closed | patch not collected | Fix broken kernel that causes assertion failure in SWDEV-245842  |
| [pull_request #1173](https://github.com/ROCm/rocBLAS/pull/1173) | merged | patch not collected | [Hotfix] Fix perf. drop for SWDEV-256648 |
| [pull_request #1217](https://github.com/ROCm/rocBLAS/pull/1217) | merged | patch not collected | Include reorg - fix for internal Header |
| [issue #1218](https://github.com/ROCm/rocBLAS/issues/1218) | closed | discussion | pytorch train FC hang on ROCm-4.5.0 with gfx803 |
| [pull_request #1239](https://github.com/ROCm/rocBLAS/pull/1239) | merged | patch not collected | Fix typo and specify repo |
| [issue #1250](https://github.com/ROCm/rocBLAS/issues/1250) | closed | discussion | [Bug]: rocBLAS doesn't build for gfx908 (MI100) |
| [issue #1254](https://github.com/ROCm/rocBLAS/issues/1254) | closed | discussion | [Bug]: Empty variable "python" |
| [issue #1255](https://github.com/ROCm/rocBLAS/issues/1255) | closed | discussion | [Bug]: wrong `#include` statement? |
| [issue #1260](https://github.com/ROCm/rocBLAS/issues/1260) | closed | discussion | [Bug]: RocBLAS fails to compile under fedora 36 |
| [pull_request #1261](https://github.com/ROCm/rocBLAS/pull/1261) | merged | patch not collected | Update tensile tag for lazy loading fix |
| [issue #1267](https://github.com/ROCm/rocBLAS/issues/1267) | closed | discussion | [Bug]: rocblas cannot load TensileLibrary.dat |
| [issue #1272](https://github.com/ROCm/rocBLAS/issues/1272) | closed | discussion | [Bug]: ROCBLAS_LOG_BENCH_PATH env variable broken for rocm 5.2.0 |
| [pull_request #1274](https://github.com/ROCm/rocBLAS/pull/1274) | merged | patch not collected | Cherry Pick Fix for old version rocm include/lib folders not removed on upgrade |
| [issue #1277](https://github.com/ROCm/rocBLAS/issues/1277) | closed | discussion | [Bug]: .co and .dat files not being generated when building with Tensile  |
| [issue #1280](https://github.com/ROCm/rocBLAS/issues/1280) | closed | discussion | [Bug]: building client fails because clang-15 cannot find ROCm device library |
| [issue #1287](https://github.com/ROCm/rocBLAS/issues/1287) | closed | discussion | [Bug]: pre_checkin_blas1_nan_check failed on Radeon 6700XT |
| [issue #1296](https://github.com/ROCm/rocBLAS/issues/1296) | closed | discussion | [Bug]: Error when compiling "ModuleNotFoundError: No module named 'Tensile.TensileCreateLibrary'" |
| [pull_request #1298](https://github.com/ROCm/rocBLAS/pull/1298) | merged | patch not collected | Hotfix: Fix offset calculation to prevent overflow if offset is really large |
| [issue #1299](https://github.com/ROCm/rocBLAS/issues/1299) | closed | discussion | [Bug]: rocBLAS error: Cannot read TensileLibrary.dat |
| [issue #1300](https://github.com/ROCm/rocBLAS/issues/1300) | closed | discussion | [Bug]: rocblas cannot load TensileLibrary.dat |
| [issue #1301](https://github.com/ROCm/rocBLAS/issues/1301) | closed | discussion | [Bug]: Different behaviour depending on include order |
| [issue #1302](https://github.com/ROCm/rocBLAS/issues/1302) | closed | discussion | [Bug]: Is latest dev branch compatible with pytorch, ROCm5.4.1? |
| [pull_request #1306](https://github.com/ROCm/rocBLAS/pull/1306) | closed | patch not collected | trtri_batched memory access fault fix (#1811) |
| [pull_request #1307](https://github.com/ROCm/rocBLAS/pull/1307) | merged | patch not collected | trtri_batched memory access fault fix (#1811) |
| [pull_request #1325](https://github.com/ROCm/rocBLAS/pull/1325) | merged | patch not collected | fixing predicate ordering for fp16alt impl to unbreak distance modes |
| [pull_request #1326](https://github.com/ROCm/rocBLAS/pull/1326) | merged | patch not collected | Port predicate ordering fix from 5.6 hotfix to 5.7 |
| [pull_request #1333](https://github.com/ROCm/rocBLAS/pull/1333) | merged | patch not collected | hotfix scal f16 kernel bug with n==1 or 2 (#1939) |
| [pull_request #1341](https://github.com/ROCm/rocBLAS/pull/1341) | merged | patch not collected | Windows Build Fix |
| [pull_request #1342](https://github.com/ROCm/rocBLAS/pull/1342) | merged | patch not collected | Updating tensile tag to include fix for i8 WMMA |
| [pull_request #1343](https://github.com/ROCm/rocBLAS/pull/1343) | merged | patch not collected | Fix build error on rocBLAS for 'no tensile' option |
| [issue #1346](https://github.com/ROCm/rocBLAS/issues/1346) | closed | discussion | [Bug]: Incorrect results when using GPUs with different architectures |
| [issue #1347](https://github.com/ROCm/rocBLAS/issues/1347) | closed | discussion | [Bug]: TensileCreateLibrary prepAsm error |
| [pull_request #1348](https://github.com/ROCm/rocBLAS/pull/1348) | closed | patch not collected | ROCm 5.7 Hotfix: Fix build error on rocBLAS for 'no tensile' option (#1967) (#1343) |
| [issue #1349](https://github.com/ROCm/rocBLAS/issues/1349) | closed | discussion | [Bug]: rocBLAS gemm in python-interface produces wrong results when called more than once |
| [issue #1350](https://github.com/ROCm/rocBLAS/issues/1350) | closed | discussion | [Bug]: rocBLAS fails tests badly in FP16 for distro packages |
| [pull_request #1351](https://github.com/ROCm/rocBLAS/pull/1351) | closed | patch not collected | Fix rmake for windows |
| [issue #1352](https://github.com/ROCm/rocBLAS/issues/1352) | closed | discussion | [Bug]: rocBLAS error: Cannot read TensileLibrary.dat: Illegal seek (AMD Radeon integrated) |
| [issue #1356](https://github.com/ROCm/rocBLAS/issues/1356) | closed | discussion | [Bug]: Failed to build rocblas-5.6.0 with Tensile from source |
| [pull_request #1357](https://github.com/ROCm/rocBLAS/pull/1357) | merged | patch not collected | updating tensile tag for forcestoresc1 arch selection fix |
| [pull_request #1361](https://github.com/ROCm/rocBLAS/pull/1361) | merged | patch not collected | Update tensile tag, include fix for hipErrorNotFound messages |
| [issue #1363](https://github.com/ROCm/rocBLAS/issues/1363) | closed | discussion | [Bug]: Failed to build rocblas-5.7.0 with Tensile from source |
| [pull_request #1368](https://github.com/ROCm/rocBLAS/pull/1368) | merged | patch not collected | Hot fix - Tensile data search path update to support asan lib |
| [pull_request #1369](https://github.com/ROCm/rocBLAS/pull/1369) | merged | patch not collected | Fix host-pointer-mode reductions for nonblocking streams |
| [issue #1375](https://github.com/ROCm/rocBLAS/issues/1375) | closed | discussion | [Bug]:  rdeps.py dont seems work anymore. |
| [issue #1379](https://github.com/ROCm/rocBLAS/issues/1379) | closed | discussion | [Bug]: Issue with CMake Configuration for ROCm BLAS |
| [issue #1386](https://github.com/ROCm/rocBLAS/issues/1386) | closed | discussion | [Bug]: Stop breaking backwards compatibility or at least warn |
| [pull_request #1387](https://github.com/ROCm/rocBLAS/pull/1387) | merged | patch not collected | fix thread-safety on tensile path detection (#2291) |
| [issue #1397](https://github.com/ROCm/rocBLAS/issues/1397) | closed | discussion | [Bug]: Tensile Library Crashes when trying to implement llama_index RAG with AMD GPU using ROCm 6.0.0 |
| [issue #1414](https://github.com/ROCm/rocBLAS/issues/1414) | closed | discussion | [Bug]: Unable to build rocBLAS 6.0.2 from source |
| [pull_request #1419](https://github.com/ROCm/rocBLAS/pull/1419) | merged | patch not collected | Merge pull request #2476 from peterjunpark/amd/peter/fix-link |
| [pull_request #1420](https://github.com/ROCm/rocBLAS/pull/1420) | closed | patch not collected | Cherry-pick contributing link fix |
| [pull_request #1421](https://github.com/ROCm/rocBLAS/pull/1421) | merged | patch not collected | Docs: cherry-pick contributing link fix |
| [issue #1422](https://github.com/ROCm/rocBLAS/issues/1422) | closed | discussion | [Bug]: Illegal Instruction Crash in librocblas.so.3 due to AVX Instructions on Non-AVX CPU |
| [issue #1425](https://github.com/ROCm/rocBLAS/issues/1425) | closed | discussion | [Bug]: rocblas_gemm_ex with m==1 fp16 inputs/outputs f32 compute slower than a quite naive gemv kernel on MI100 |
| [pull_request #1430](https://github.com/ROCm/rocBLAS/pull/1430) | merged | patch not collected | Fix duplicate solutions (#2503) |
| [pull_request #1435](https://github.com/ROCm/rocBLAS/pull/1435) | merged | patch not collected | [hotfix] fix fortran stbsv_strided_batched_64 binding (#2544) |
| [pull_request #1440](https://github.com/ROCm/rocBLAS/pull/1440) | merged | patch not collected | fix gfortran packaging dependency on mariner os (#2557) |
| [issue #1448](https://github.com/ROCm/rocBLAS/issues/1448) | closed | discussion | [Bug]: rocblas link fails with relocation R_X86_64_PC32 out of range |
| [pull_request #1452](https://github.com/ROCm/rocBLAS/pull/1452) | merged | patch not collected | Add documentation fixes to 6.2 release branch |
| [pull_request #1455](https://github.com/ROCm/rocBLAS/pull/1455) | closed | patch not collected | fix(tensile_host): fix solutions for gfx103x not able to load |
| [issue #1456](https://github.com/ROCm/rocBLAS/issues/1456) | closed | discussion | [Bug]: rocblas-bench `--verify` / `-v` option seems to be ignored. |
| [pull_request #1469](https://github.com/ROCm/rocBLAS/pull/1469) | closed | patch not collected | Apply SGEMM TN bug fix for get solutions gtest |
| [pull_request #1470](https://github.com/ROCm/rocBLAS/pull/1470) | merged | patch not collected | Fix SGEMM TN get solutions gtest failure |
| [pull_request #1473](https://github.com/ROCm/rocBLAS/pull/1473) | merged | patch not collected | Hotfix: fix for aldebaran DGEMM NT mismatch issue |
| [pull_request #1480](https://github.com/ROCm/rocBLAS/pull/1480) | merged | patch not collected | Fix SGEMM TN duplicate sizes |
| [pull_request #1482](https://github.com/ROCm/rocBLAS/pull/1482) | merged | patch not collected | Update tensile_tag.txt for venv fix |
| [pull_request #1490](https://github.com/ROCm/rocBLAS/pull/1490) | merged | patch not collected | Fix SGEMM TN getsolutions gtest failure |
| [pull_request #1494](https://github.com/ROCm/rocBLAS/pull/1494) | merged | patch not collected | Fix link to device memory allocation in contributing doc 6.2 version |
| [pull_request #1495](https://github.com/ROCm/rocBLAS/pull/1495) | merged | patch not collected | Fix link to device memory allocation in contributing doc 6.2 version … |
| [pull_request #1496](https://github.com/ROCm/rocBLAS/pull/1496) | merged | patch not collected | Fix link to device memory allocation in contributing doc 6.2 version … |
| [pull_request #1497](https://github.com/ROCm/rocBLAS/pull/1497) | merged | patch not collected | Fix link to device memory allocation in contributing doc 6.2 version … |
| [pull_request #1505](https://github.com/ROCm/rocBLAS/pull/1505) | merged | patch not collected | fixes random failures in ILP64 iamax iamin (#2738) |
| [issue #1509](https://github.com/ROCm/rocBLAS/issues/1509) | closed | discussion | [Bug]: A few gemm_ex solutions allocate an unusually large workspace. |
| [pull_request #1511](https://github.com/ROCm/rocBLAS/pull/1511) | merged | patch not collected | RPM strip fix |
| [issue #1516](https://github.com/ROCm/rocBLAS/issues/1516) | closed | discussion | [Bug]: rocblas taking over an hour to install, roclas-bench unavailable after installation |
| [issue #1525](https://github.com/ROCm/rocBLAS/issues/1525) | closed | discussion | [Bug]: Poor default Tensile_COMPILER on Linux |
| [issue #1529](https://github.com/ROCm/rocBLAS/issues/1529) | closed | discussion | [Bug]: rocblas_gemm_ex returns rocblas_status_internal_error in specific order |
| [pull_request #1531](https://github.com/ROCm/rocBLAS/pull/1531) | merged | patch not collected | Hotfix gfx12 fixes |
| [pull_request #1532](https://github.com/ROCm/rocBLAS/pull/1532) | merged | patch not collected | Added kernels for large-strided DGEMM, CGEMM, ZGEMM (#2804) |
| [pull_request #1538](https://github.com/ROCm/rocBLAS/pull/1538) | merged | patch not collected | Fix rocTX logging |
| [pull_request #1539](https://github.com/ROCm/rocBLAS/pull/1539) | merged | patch not collected | fix dot large N batched bug (#2836) |
| [pull_request #1542](https://github.com/ROCm/rocBLAS/pull/1542) | merged | patch not collected | Fix static build errors  |
| [issue #1547](https://github.com/ROCm/rocBLAS/issues/1547) | closed | discussion | [Bug]: Error copying file (if different) |
| [issue #1554](https://github.com/ROCm/rocBLAS/issues/1554) | closed | discussion | [Bug]: rocblas-bench gemm_ex is broken on devices without mfma and wmma |
| [pull_request #1557](https://github.com/ROCm/rocBLAS/pull/1557) | merged | patch not collected | fix yaml formatting (#2886) |
| [pull_request #1571](https://github.com/ROCm/rocBLAS/pull/1571) | merged | patch not collected | Cherry pick verbosity fix |
| [pull_request #1575](https://github.com/ROCm/rocBLAS/pull/1575) | merged | patch not collected | stress tests fix gemm bad strides and misc cleanup |
| [pull_request #1576](https://github.com/ROCm/rocBLAS/pull/1576) | merged | patch not collected | Fixing Deprecation Doc |
| [issue #1579](https://github.com/ROCm/rocBLAS/issues/1579) | closed | discussion | [Bug]: use roctracer/roctx.h without cmake find_package |
| [pull_request #1590](https://github.com/ROCm/rocBLAS/pull/1590) | merged | patch not collected | Fix compilation error due to missing rocTX library |
| [pull_request #1591](https://github.com/ROCm/rocBLAS/pull/1591) | merged | patch not collected | Compatibility fixes for building on Windows. |
| [pull_request #1601](https://github.com/ROCm/rocBLAS/pull/1601) | closed | patch not collected | Fix casing on OpenBLAS package for Windows compatibility |
| [pull_request #1602](https://github.com/ROCm/rocBLAS/pull/1602) | merged | patch not collected | Fix CMAKE_INSTALL_PREFIX init behavior on Win32. |
| [pull_request #1639](https://github.com/ROCm/rocBLAS/pull/1639) | merged | patch not collected | Swdev 537366 perf regression on gfx950 |
| [issue #1649](https://github.com/ROCm/rocBLAS/issues/1649) | closed | discussion | [Bug]: numerical issues with cudagraph replay |
| [pull_request #1658](https://github.com/ROCm/rocBLAS/pull/1658) | merged | patch not collected | fix warnings |
| [pull_request #1662](https://github.com/ROCm/rocBLAS/pull/1662) | merged | patch not collected | fix explicit specialization cannot have a storage class warnings (#1658) |
| [issue #1682](https://github.com/ROCm/rocBLAS/issues/1682) | open | discussion | ROCm: trsm_batched managed workspace mode aborts on gfx1200 |
