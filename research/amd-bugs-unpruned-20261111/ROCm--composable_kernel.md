# ROCm/composable_kernel: unpruned collection

All rows are retained for later review. Collection is not technical validation.

| Record | State | Evidence | Title |
|---|---|---|---|
| [pull_request #1](https://github.com/ROCm/composable_kernel/pull/1) | merged | available | fix building issue |
| [pull_request #22](https://github.com/ROCm/composable_kernel/pull/22) | merged | available | Xdlops refactor fix |
| [pull_request #24](https://github.com/ROCm/composable_kernel/pull/24) | merged | available | Misc fixes |
| [pull_request #33](https://github.com/ROCm/composable_kernel/pull/33) | closed | available | Miopen downstream reduction fix generic |
| [pull_request #34](https://github.com/ROCm/composable_kernel/pull/34) | merged | available | [MIOpen Downstream] Fix Reduction Kernel |
| [pull_request #39](https://github.com/ROCm/composable_kernel/pull/39) | merged | available | fix typo in ThreadwiseTensorSliceTransfer_v2 |
| [issue #40](https://github.com/ROCm/composable_kernel/issues/40) | closed | discussion | ConvBackwardWeightAlgo::V4R4R5XDLATOMICNHWC failure |
| [pull_request #42](https://github.com/ROCm/composable_kernel/pull/42) | closed | available | fix split wrw kpad issue |
| [pull_request #44](https://github.com/ROCm/composable_kernel/pull/44) | merged | available | [Bug Fix] GridwiseGemm_bk0mk1_bk0nk1_mn_xdlops_v2r4 loop issue |
| [pull_request #45](https://github.com/ROCm/composable_kernel/pull/45) | merged | available | [Bug fix] GridwiseGemm_k0mk1_k0nk1_mn_xdlops_v2r3 k0 main loop |
| [pull_request #56](https://github.com/ROCm/composable_kernel/pull/56) | merged | available | [WIP] Fix matrix layout naming convention |
| [issue #57](https://github.com/ROCm/composable_kernel/issues/57) | closed | discussion | Bug when reading data that is invalid from dynamic buffer,  |
| [pull_request #61](https://github.com/ROCm/composable_kernel/pull/61) | merged | available | fix ReLU formula |
| [pull_request #64](https://github.com/ROCm/composable_kernel/pull/64) | merged | available | Manually apply bug fix changes in pr #63 |
| [pull_request #66](https://github.com/ROCm/composable_kernel/pull/66) | merged | available | Fix building issue for examples |
| [pull_request #81](https://github.com/ROCm/composable_kernel/pull/81) | merged | available | Hot fix for build breaks |
| [issue #95](https://github.com/ROCm/composable_kernel/issues/95) | closed | discussion | conv2d_fwd_xdl_bias_relu_atomic_add incorrect results. |
| [issue #105](https://github.com/ROCm/composable_kernel/issues/105) | closed | discussion | There is a backward data error when filter is 1x1 and stride=2 |
| [pull_request #107](https://github.com/ROCm/composable_kernel/pull/107) | merged | available | [bug fix] fix typo in PR #101 |
| [pull_request #109](https://github.com/ROCm/composable_kernel/pull/109) | merged | available | Fix Tests build |
| [pull_request #111](https://github.com/ROCm/composable_kernel/pull/111) | merged | available | Revert changes in threadwise copy due to PR #101  |
| [pull_request #117](https://github.com/ROCm/composable_kernel/pull/117) | closed | file_patches_available | Fix threadwise copy error in reduction |
| [issue #121](https://github.com/ROCm/composable_kernel/issues/121) | closed | discussion | Possible bug in reduction |
| [issue #129](https://github.com/ROCm/composable_kernel/issues/129) | closed | discussion | 9110 compiler issue |
| [pull_request #132](https://github.com/ROCm/composable_kernel/pull/132) | merged | available | Fix conv2d bwd data bug when  filter is 1x1 and stride = 2 |
| [issue #135](https://github.com/ROCm/composable_kernel/issues/135) | closed | discussion | NaNs for BF16 2D/3D convolution forward. |
| [issue #138](https://github.com/ROCm/composable_kernel/issues/138) | closed | discussion | Fix int8 GEMM performance issue |
| [pull_request #143](https://github.com/ROCm/composable_kernel/pull/143) | merged | available | Re-enable op disabled in ckProfiler by mistake previously |
| [pull_request #150](https://github.com/ROCm/composable_kernel/pull/150) | merged | available | Grouped gemm test fix |
| [pull_request #158](https://github.com/ROCm/composable_kernel/pull/158) | closed | available | Change __launch_bounds__ "min block per CU" to 1 |
| [pull_request #160](https://github.com/ROCm/composable_kernel/pull/160) | merged | available | Fix return type to be conformant with CTest. |
| [issue #164](https://github.com/ROCm/composable_kernel/issues/164) | closed | discussion | batched-GEMM memory access fault |
| [pull_request #171](https://github.com/ROCm/composable_kernel/pull/171) | merged | available | Fix build failure on develop branch |
| [issue #173](https://github.com/ROCm/composable_kernel/issues/173) | closed | discussion | backward data v4r1 have an issue on  rocm5.0 |
| [pull_request #176](https://github.com/ROCm/composable_kernel/pull/176) | merged | available | Fix typo in batched gemm profiler |
| [pull_request #189](https://github.com/ROCm/composable_kernel/pull/189) | merged | available | Fix `clang-format` |
| [pull_request #194](https://github.com/ROCm/composable_kernel/pull/194) | merged | available | Profiler: fix fp32 c-shuffle gemm tuning parameter |
| [pull_request #205](https://github.com/ROCm/composable_kernel/pull/205) | merged | available | fix clang format for device_batched_gemm_xdl.hpp |
| [issue #207](https://github.com/ROCm/composable_kernel/issues/207) | closed | discussion | CK fails to build for gfx90a on ROCm 5.0.0 |
| [pull_request #215](https://github.com/ROCm/composable_kernel/pull/215) | closed | available | Fix the tolerance range for gemm fp32 test. Prevent rounding error in CI test |
| [issue #216](https://github.com/ROCm/composable_kernel/issues/216) | closed | discussion | Some kernels have verification failures if enabled inter-wave scheduling  |
| [pull_request #217](https://github.com/ROCm/composable_kernel/pull/217) | closed | available | Fix test gemm |
| [issue #222](https://github.com/ROCm/composable_kernel/issues/222) | closed | discussion | Report "SmallVector unable to grow", when compiling |
| [issue #223](https://github.com/ROCm/composable_kernel/issues/223) | closed | discussion | Fp64 xdlops gemm, some config give error result on rocm 5.1 |
| [pull_request #224](https://github.com/ROCm/composable_kernel/pull/224) | merged | available | Post PR183 review fixes. |
| [issue #225](https://github.com/ROCm/composable_kernel/issues/225) | closed | discussion | GEMM MK_NK_MN incorrect results |
| [issue #227](https://github.com/ROCm/composable_kernel/issues/227) | closed | discussion | github allow "merge" PR even CI is not finished |
| [pull_request #231](https://github.com/ROCm/composable_kernel/pull/231) | merged | available | Fix split-k gemm test |
| [issue #236](https://github.com/ROCm/composable_kernel/issues/236) | closed | discussion | example_conv2d_fwd_xdl_bias_relu_add produce wrong result |
| [pull_request #246](https://github.com/ROCm/composable_kernel/pull/246) | merged | available | fix build |
| [pull_request #255](https://github.com/ROCm/composable_kernel/pull/255) | merged | available | minor fix for recent PR |
| [pull_request #256](https://github.com/ROCm/composable_kernel/pull/256) | closed | file_patches_available | Wrong crossing |
| [pull_request #258](https://github.com/ROCm/composable_kernel/pull/258) | merged | available | Fixing conv bug  |
| [pull_request #260](https://github.com/ROCm/composable_kernel/pull/260) | merged | available | Minor fix for recent PR |
| [pull_request #271](https://github.com/ROCm/composable_kernel/pull/271) | merged | available | [conv2d][fwd][bug-fix]fix conv2d fwd bias relu add compute error |
| [pull_request #286](https://github.com/ROCm/composable_kernel/pull/286) | merged | available | [bug fix]use universal workspace pointer in bwd-weight |
| [pull_request #293](https://github.com/ROCm/composable_kernel/pull/293) | merged | available | Update the usage of builtin intrinsic sched_barrier  |
| [pull_request #294](https://github.com/ROCm/composable_kernel/pull/294) | merged | available | fix Issue 291 |
| [pull_request #308](https://github.com/ROCm/composable_kernel/pull/308) | merged | available | Remove incorrect old packaging statement |
| [pull_request #313](https://github.com/ROCm/composable_kernel/pull/313) | merged | available | Grouped Gemm ckProfiler hotfix |
| [pull_request #314](https://github.com/ROCm/composable_kernel/pull/314) | merged | available | add batch_stride into batched gemm |
| [pull_request #323](https://github.com/ROCm/composable_kernel/pull/323) | merged | available | Fix sporadic standalone softmax validation failure |
| [pull_request #328](https://github.com/ROCm/composable_kernel/pull/328) | merged | available | minor fix in gemm client example |
| [pull_request #344](https://github.com/ROCm/composable_kernel/pull/344) | merged | available | fix bug in gemm profiler |
| [pull_request #348](https://github.com/ROCm/composable_kernel/pull/348) | merged | available | Fix QA, allow switching compiler versions, fix google test compilation error. |
| [pull_request #353](https://github.com/ROCm/composable_kernel/pull/353) | merged | available | Build docker only once in CI, fix conv_bwd logfile names. |
| [pull_request #355](https://github.com/ROCm/composable_kernel/pull/355) | merged | available | Post-Merge Fix for PR #349 |
| [pull_request #357](https://github.com/ROCm/composable_kernel/pull/357) | merged | available | fix build issue |
| [issue #358](https://github.com/ROCm/composable_kernel/issues/358) | closed | discussion | random failure of example_gemm_max_xdl_fp16 on gfx908 (but pass on gfx90a) |
| [pull_request #371](https://github.com/ROCm/composable_kernel/pull/371) | merged | available | Fix bug of CI fail for gemm_reduce_max |
| [pull_request #388](https://github.com/ROCm/composable_kernel/pull/388) | merged | available | Fix the slow cpu reference batched gemm kernels. |
| [issue #390](https://github.com/ROCm/composable_kernel/issues/390) | closed | discussion | Gemm reduction wrong results with int8 and UnaryDivide |
| [pull_request #409](https://github.com/ROCm/composable_kernel/pull/409) | merged | available | Fix gemm-softmax-gemm-permute padding cases |
| [pull_request #418](https://github.com/ROCm/composable_kernel/pull/418) | merged | available | Fix device instance libarary to include all instances |
| [pull_request #427](https://github.com/ROCm/composable_kernel/pull/427) | merged | available | fix build |
| [pull_request #434](https://github.com/ROCm/composable_kernel/pull/434) | merged | available | fix build |
| [pull_request #437](https://github.com/ROCm/composable_kernel/pull/437) | merged | available | Replace the obsolete offload-arch flags with GPU_TARGETS and fix a bug. |
| [pull_request #440](https://github.com/ROCm/composable_kernel/pull/440) | closed | available | Replace offload-arch with GPU_TARGETS and fix build error in Client App. |
| [pull_request #448](https://github.com/ROCm/composable_kernel/pull/448) | merged | available | Fix bug of layernorm ckProfiler and refine code |
| [pull_request #451](https://github.com/ROCm/composable_kernel/pull/451) | merged | available | Fix build issues, set new compiler default, etc. |
| [pull_request #470](https://github.com/ROCm/composable_kernel/pull/470) | merged | available | Fix build issue and schedule daily tests with latest staging compiler version. |
| [pull_request #472](https://github.com/ROCm/composable_kernel/pull/472) | merged | available | Fix wrong command format in README (CMake configuration) |
| [pull_request #473](https://github.com/ROCm/composable_kernel/pull/473) | merged | available | fix missing -fPIC flag for conv3d_fwd instance lib |
| [pull_request #482](https://github.com/ROCm/composable_kernel/pull/482) | merged | available | Fix Batched Gemm op for int8 data |
| [pull_request #495](https://github.com/ROCm/composable_kernel/pull/495) | merged | available | fix the script parsing the QA results |
| [pull_request #506](https://github.com/ROCm/composable_kernel/pull/506) | merged | available | Fix build errors on CI server |
| [pull_request #507](https://github.com/ROCm/composable_kernel/pull/507) | merged | available | Fix more build errors on CI server |
| [pull_request #510](https://github.com/ROCm/composable_kernel/pull/510) | merged | available | fix GetTypeString |
| [issue #512](https://github.com/ROCm/composable_kernel/issues/512) | closed | discussion | Gemm produce incorrect result under certain input shape configuration |
| [pull_request #524](https://github.com/ROCm/composable_kernel/pull/524) | merged | available | Fix Grouped ConvBwdWeight test case failure |
| [pull_request #526](https://github.com/ROCm/composable_kernel/pull/526) | merged | available | Fix bug where scaling may not be applied in some code path |
| [pull_request #530](https://github.com/ROCm/composable_kernel/pull/530) | merged | available | Fix CI error. |
| [issue #536](https://github.com/ROCm/composable_kernel/issues/536) | closed | discussion | IsSupportedArgument is returning true for the below convolution-bias-activation configuration for  |
| [issue #537](https://github.com/ROCm/composable_kernel/issues/537) | closed | discussion | Numerical error for convolution-bias-activation CK kernel |
| [issue #546](https://github.com/ROCm/composable_kernel/issues/546) | closed | discussion | Incorrect results for DeviceBatchedGemmMultipleDGemmMultipleD_Xdl_CShuffle |
| [issue #548](https://github.com/ROCm/composable_kernel/issues/548) | closed | discussion | error: use of undeclared identifier '__builtin_amdgcn_sched_barrier'; did you mean '__builtin_amdgcn_s_getreg'?             __builtin_amdgcn_sched_barrier(0); |
| [pull_request #555](https://github.com/ROCm/composable_kernel/pull/555) | merged | available | fix a bug for 6-dim kernels |
| [pull_request #572](https://github.com/ROCm/composable_kernel/pull/572) | merged | available | Fix CI issues. |
| [pull_request #574](https://github.com/ROCm/composable_kernel/pull/574) | merged | available | fixed bug in philox_rand.hpp |
| [pull_request #578](https://github.com/ROCm/composable_kernel/pull/578) | merged | available | Fix a couple more CI issues. |
| [pull_request #591](https://github.com/ROCm/composable_kernel/pull/591) | merged | available | fix a bug when building for gfx1030 target. |
| [pull_request #597](https://github.com/ROCm/composable_kernel/pull/597) | merged | available | [Navi3x Bug Fix] fix typo to accept MNKPadding flag correctly. |
| [pull_request #603](https://github.com/ROCm/composable_kernel/pull/603) | merged | available | Add a denorm test fix |
| [pull_request #612](https://github.com/ROCm/composable_kernel/pull/612) | merged | available | [Navi3x] Multiple issue fix |
| [pull_request #616](https://github.com/ROCm/composable_kernel/pull/616) | merged | available | fix a bug with non-dword-aligned offset when OOB, in case crash |
| [issue #622](https://github.com/ROCm/composable_kernel/issues/622) | closed | discussion | Debug build crash due to c assert |
| [pull_request #623](https://github.com/ROCm/composable_kernel/pull/623) | closed | available | fix names |
| [pull_request #629](https://github.com/ROCm/composable_kernel/pull/629) | merged | available | Fix debug build crash due to c assert |
| [issue #634](https://github.com/ROCm/composable_kernel/issues/634) | closed | discussion | WMMA convolution kernel crashes on 7900 XT |
| [issue #637](https://github.com/ROCm/composable_kernel/issues/637) | closed | discussion | One instance of DeviceBatchedGemmSoftmaxGemmPermute_Xdl_CShuffle is numerically incorrect on MI100 |
| [pull_request #639](https://github.com/ROCm/composable_kernel/pull/639) | merged | available | [Navi3x]Fix arch limitation bug |
| [pull_request #648](https://github.com/ROCm/composable_kernel/pull/648) | merged | available | Fix the test 'TestGroupedConvndBwdWeight' |
| [pull_request #649](https://github.com/ROCm/composable_kernel/pull/649) | merged | available | [Navi3x] Fix Gridwise_multiple_d operation |
| [pull_request #659](https://github.com/ROCm/composable_kernel/pull/659) | merged | available | [Navi3x] Fix 3rd dword of buffer source descriptor |
| [issue #666](https://github.com/ROCm/composable_kernel/issues/666) | closed | discussion | [CI] splitK_gemm related tests failing after #644 and ROCm 5.5 dockers |
| [issue #671](https://github.com/ROCm/composable_kernel/issues/671) | closed | discussion | Severe FP16 conv precision and perf regression on gfx90a |
| [pull_request #673](https://github.com/ROCm/composable_kernel/pull/673) | merged | available | add a marco to turn on/off denorm fix (off by default) |
| [pull_request #676](https://github.com/ROCm/composable_kernel/pull/676) | merged | available | [Navi3x] Fix a typo |
| [pull_request #678](https://github.com/ROCm/composable_kernel/pull/678) | merged | available | Add more macros to turn on/off denorm fix |
| [pull_request #680](https://github.com/ROCm/composable_kernel/pull/680) | merged | available | [Navi3x] add vector load check |
| [issue #688](https://github.com/ROCm/composable_kernel/issues/688) | closed | discussion | [Quality] Fix unsafe-buffer-usage in amd_inline_asm.hpp and generic_memory_space_atomic.hp |
| [pull_request #694](https://github.com/ROCm/composable_kernel/pull/694) | merged | available | Fix grouped_gemm_splitk kernels on MI300. |
| [pull_request #695](https://github.com/ROCm/composable_kernel/pull/695) | merged | available | Fix the group of quantization_int8 kernels on MI300. |
| [pull_request #698](https://github.com/ROCm/composable_kernel/pull/698) | closed | available | Fix uninitialized data members if create tensor descriptor on device side |
| [pull_request #703](https://github.com/ROCm/composable_kernel/pull/703) | closed | available | fix bmm rrr device op  bugs |
| [pull_request #707](https://github.com/ROCm/composable_kernel/pull/707) | merged | available | Multiple fixes to GroupedGemm+SplitK |
| [pull_request #716](https://github.com/ROCm/composable_kernel/pull/716) | merged | available | [Navi3x bug fix] fix wmma gemm int8; add grouped conv int8 example |
| [pull_request #733](https://github.com/ROCm/composable_kernel/pull/733) | merged | available | Fix flash attn mask bug |
| [pull_request #738](https://github.com/ROCm/composable_kernel/pull/738) | merged | available | Fix incomplete object size (=4n + 3) support of amd_wave_read_first_lane() |
| [pull_request #740](https://github.com/ROCm/composable_kernel/pull/740) | merged | available | fix clang format |
| [issue #742](https://github.com/ROCm/composable_kernel/issues/742) | closed | discussion | Dockerfile issue with command `--mount-type`? |
| [pull_request #751](https://github.com/ROCm/composable_kernel/pull/751) | merged | available | Minor bug - fix args |
| [pull_request #753](https://github.com/ROCm/composable_kernel/pull/753) | merged | available | Fix the daily CI job with latest staging compiler. |
| [pull_request #784](https://github.com/ROCm/composable_kernel/pull/784) | merged | available | Fix copyrights for DeviceBatchedGemmMultipleD_Dl |
| [pull_request #785](https://github.com/ROCm/composable_kernel/pull/785) | merged | available | Fix fp8 gemm arch |
| [pull_request #812](https://github.com/ROCm/composable_kernel/pull/812) | merged | available | Fix tensor dim of exmaple of put element |
| [issue #831](https://github.com/ROCm/composable_kernel/issues/831) | closed | discussion | Correctness and Performance in example_gemm_xdl_fp16 |
| [pull_request #846](https://github.com/ROCm/composable_kernel/pull/846) | merged | available | Additional fixing following last commit for using single d0 and d1 bias |
| [pull_request #848](https://github.com/ROCm/composable_kernel/pull/848) | merged | available | Fix transform and instances for grouped conv bwd data |
| [pull_request #849](https://github.com/ROCm/composable_kernel/pull/849) | merged | available | Fix datatype in inner_product when V_DOT2 is disabled |
| [issue #854](https://github.com/ROCm/composable_kernel/issues/854) | closed | discussion | [conv2d] some instances are missing in latest CK and causing downstream component to fail |
| [pull_request #856](https://github.com/ROCm/composable_kernel/pull/856) | merged | available | [HotFix] add config and version files to pass on build info |
| [pull_request #859](https://github.com/ROCm/composable_kernel/pull/859) | merged | available | fix to  include <numeric> |
| [pull_request #875](https://github.com/ROCm/composable_kernel/pull/875) | merged | available | fix gemm_streamk example on mi300 |
| [pull_request #876](https://github.com/ROCm/composable_kernel/pull/876) | merged | available | Fix K padding calculation for grouped conv data |
| [pull_request #880](https://github.com/ROCm/composable_kernel/pull/880) | merged | available | Fix config header installation |
| [issue #883](https://github.com/ROCm/composable_kernel/issues/883) | closed | discussion | Strided batched gemm accuracy issue |
| [pull_request #890](https://github.com/ROCm/composable_kernel/pull/890) | merged | available | fix syntax |
| [pull_request #895](https://github.com/ROCm/composable_kernel/pull/895) | closed | available | Fix elementwise op passing |
| [pull_request #901](https://github.com/ROCm/composable_kernel/pull/901) | merged | available | Fix DL GEMM instances with too large vector size |
| [issue #911](https://github.com/ROCm/composable_kernel/issues/911) | closed | discussion | Fix  GetWorkspaceSize() in some device operator  |
| [pull_request #926](https://github.com/ROCm/composable_kernel/pull/926) | merged | available | fix the ckprofiler package build in a loop |
| [pull_request #927](https://github.com/ROCm/composable_kernel/pull/927) | merged | available | fix the building of the amd-stg-open compiler |
| [issue #928](https://github.com/ROCm/composable_kernel/issues/928) | closed | discussion | DTYPES : some newly created instances are not well protected |
| [pull_request #941](https://github.com/ROCm/composable_kernel/pull/941) | merged | available | Two tiny fixes |
| [pull_request #951](https://github.com/ROCm/composable_kernel/pull/951) | merged | available | Fix gemm_splitk test, add hip_check_error after kernel calls in kernel_launch. |
| [pull_request #975](https://github.com/ROCm/composable_kernel/pull/975) | merged | available | Fixed f8_gemm NaN |
| [pull_request #980](https://github.com/ROCm/composable_kernel/pull/980) | merged | available | fix mha bwd  IsSupportedArgument |
| [pull_request #981](https://github.com/ROCm/composable_kernel/pull/981) | merged | available | Fix MNKPadding in gridwise_gemm_xdlops_v2r3 |
| [pull_request #989](https://github.com/ROCm/composable_kernel/pull/989) | merged | available | Fix instances dtype check |
| [pull_request #991](https://github.com/ROCm/composable_kernel/pull/991) | closed | available | Fix gemm splik  |
| [pull_request #994](https://github.com/ROCm/composable_kernel/pull/994) | merged | available | Misc fixes  |
| [pull_request #998](https://github.com/ROCm/composable_kernel/pull/998) | merged | available | Fix the DL kernel issues on Navi3x. |
| [pull_request #1003](https://github.com/ROCm/composable_kernel/pull/1003) | merged | available | Fix bf8 conversion issues |
| [pull_request #1011](https://github.com/ROCm/composable_kernel/pull/1011) | merged | available | Fix the fp8 gemm for large tensors on MI300. |
| [issue #1016](https://github.com/ROCm/composable_kernel/issues/1016) | closed | discussion | Call wrong add instances function when set computetype to f8 in group fwd convolution |
| [pull_request #1021](https://github.com/ROCm/composable_kernel/pull/1021) | closed | available | Fix build with cmake-ck-dev.sh |
| [pull_request #1026](https://github.com/ROCm/composable_kernel/pull/1026) | merged | available | fix flash attention bwd output d0 grad |
| [issue #1038](https://github.com/ROCm/composable_kernel/issues/1038) | closed | discussion | Bug: Filter1x1Stride1Pad0  and Filter1x1Pad0  |
| [pull_request #1040](https://github.com/ROCm/composable_kernel/pull/1040) | merged | available | Fix check for conv Fwd Filter1x1Pad0 |
| [pull_request #1046](https://github.com/ROCm/composable_kernel/pull/1046) | merged | available | fix build issue |
| [pull_request #1055](https://github.com/ROCm/composable_kernel/pull/1055) | merged | available | Fix cluster length arrange order in fp16 GEMM example |
| [pull_request #1060](https://github.com/ROCm/composable_kernel/pull/1060) | merged | available | Fix y and y_grad data vector load size for flash attention |
| [pull_request #1066](https://github.com/ROCm/composable_kernel/pull/1066) | merged | available | Fix IsSupported check in the contraction op |
| [pull_request #1067](https://github.com/ROCm/composable_kernel/pull/1067) | merged | available | fix typo |
| [issue #1070](https://github.com/ROCm/composable_kernel/issues/1070) | closed | discussion | 3D Group Convolution BWD and Weight Update passes fail when pads and strides are not all 1s |
| [pull_request #1072](https://github.com/ROCm/composable_kernel/pull/1072) | closed | available | ROCm Node Fix |
| [pull_request #1085](https://github.com/ROCm/composable_kernel/pull/1085) | merged | available | [Doc][Werror] Fix security alerts and sync with MIOpen |
| [pull_request #1087](https://github.com/ROCm/composable_kernel/pull/1087) | merged | available | Fix the CI builds using clang++ directly. |
| [pull_request #1095](https://github.com/ROCm/composable_kernel/pull/1095) | merged | available | fix clang format |
| [pull_request #1099](https://github.com/ROCm/composable_kernel/pull/1099) | merged | available | Fix the f8 conversion bugs |
| [pull_request #1109](https://github.com/ROCm/composable_kernel/pull/1109) | merged | available | Fix results verify in test_tensor |
| [pull_request #1114](https://github.com/ROCm/composable_kernel/pull/1114) | merged | available | Transpose profiler fix |
| [pull_request #1117](https://github.com/ROCm/composable_kernel/pull/1117) | merged | available | fix the cmake option syntax |
| [pull_request #1120](https://github.com/ROCm/composable_kernel/pull/1120) | merged | available | fix dockerfile syntax for test compilers |
| [pull_request #1141](https://github.com/ROCm/composable_kernel/pull/1141) | merged | available | Fix possible linting errors in changelog |
| [pull_request #1142](https://github.com/ROCm/composable_kernel/pull/1142) | merged | available | Fixing most of the cppcheck errors. |
| [pull_request #1143](https://github.com/ROCm/composable_kernel/pull/1143) | merged | available | fix CK path for hipTensor |
| [pull_request #1183](https://github.com/ROCm/composable_kernel/pull/1183) | merged | available | Fix example_gemm_xdl_fp8 |
| [pull_request #1188](https://github.com/ROCm/composable_kernel/pull/1188) | merged | available | Refactor tolerances for correctness check in gemm op |
| [pull_request #1191](https://github.com/ROCm/composable_kernel/pull/1191) | merged | available | Cherrypick codeowners and link fix, bump rocm-docs-core |
| [pull_request #1192](https://github.com/ROCm/composable_kernel/pull/1192) | merged | available | Fix warnings during wrapper docs generation |
| [pull_request #1206](https://github.com/ROCm/composable_kernel/pull/1206) | merged | available | Fix a couple of docker issues. |
| [pull_request #1229](https://github.com/ROCm/composable_kernel/pull/1229) | merged | available | fix the latest errors with staging compiler |
| [pull_request #1244](https://github.com/ROCm/composable_kernel/pull/1244) | merged | available | docs: fix broken contributing link |
| [pull_request #1245](https://github.com/ROCm/composable_kernel/pull/1245) | merged | available | docs: fix broken contributing link (#1244) |
| [issue #1252](https://github.com/ROCm/composable_kernel/issues/1252) | closed | discussion | Numerical errors found in convolution backward data kernel using detetctron2 data |
| [pull_request #1257](https://github.com/ROCm/composable_kernel/pull/1257) | merged | available | Fix contraction IsSupported checks |
| [pull_request #1267](https://github.com/ROCm/composable_kernel/pull/1267) | merged | available | Fix example CMakeLists.txt |
| [pull_request #1270](https://github.com/ROCm/composable_kernel/pull/1270) | merged | available | Fix instance deprecation |
| [pull_request #1282](https://github.com/ROCm/composable_kernel/pull/1282) | merged | available | fix the output formatting for staging compiler. |
| [pull_request #1284](https://github.com/ROCm/composable_kernel/pull/1284) | merged | available | Fix MakeArgument in GroupedGEMM multiple D tile loop |
| [pull_request #1287](https://github.com/ROCm/composable_kernel/pull/1287) | merged | available | [CK_TILE] fix some rand number init |
| [pull_request #1290](https://github.com/ROCm/composable_kernel/pull/1290) | merged | available | Fix issue #1276. |
| [pull_request #1292](https://github.com/ROCm/composable_kernel/pull/1292) | merged | available | Fix compile error |
| [pull_request #1313](https://github.com/ROCm/composable_kernel/pull/1313) | merged | available | Post-merge fix of PR 1300 |
| [pull_request #1328](https://github.com/ROCm/composable_kernel/pull/1328) | merged | available | Fix nhwgc f16 wmma instances |
| [pull_request #1336](https://github.com/ROCm/composable_kernel/pull/1336) | merged | available | Fix continous dim selection in contraction |
| [pull_request #1337](https://github.com/ROCm/composable_kernel/pull/1337) | merged | available | Fix to the using of static_for in  amd_buffer_addressing.hpp |
| [pull_request #1342](https://github.com/ROCm/composable_kernel/pull/1342) | merged | available | Fix cmake warnings |
| [pull_request #1350](https://github.com/ROCm/composable_kernel/pull/1350) | merged | available | Fix in dropout lambda to avoid the compiling issue on some docker/compiler |
| [pull_request #1352](https://github.com/ROCm/composable_kernel/pull/1352) | merged | available | Fix FA bwd alibi+causal NaN errors |
| [pull_request #1358](https://github.com/ROCm/composable_kernel/pull/1358) | closed | available | fix build issues on gfx1100 alone |
| [pull_request #1368](https://github.com/ROCm/composable_kernel/pull/1368) | merged | available | Fix the optional ckProfiler grouped_gemm arguments. |
| [issue #1371](https://github.com/ROCm/composable_kernel/issues/1371) | closed | discussion | Limit specific instruction tests to proper platforms |
| [pull_request #1372](https://github.com/ROCm/composable_kernel/pull/1372) | merged | available | Fix issue with multiple targets and remove smfmac tests from unsupported test targets |
| [pull_request #1376](https://github.com/ROCm/composable_kernel/pull/1376) | merged | available | Fix the cmake logic when building with INSTANCES_ONLY=ON. |
| [pull_request #1398](https://github.com/ROCm/composable_kernel/pull/1398) | merged | available | fix ASAN target list |
| [pull_request #1399](https://github.com/ROCm/composable_kernel/pull/1399) | merged | available | fix ASAN target list [staging] |
| [issue #1438](https://github.com/ROCm/composable_kernel/issues/1438) | closed | discussion | [BUG]:  when enable arg.print() got print errors    |
| [pull_request #1440](https://github.com/ROCm/composable_kernel/pull/1440) | merged | available | Fix for beta!=0 in reduce |
| [pull_request #1446](https://github.com/ROCm/composable_kernel/pull/1446) | merged | available | Fix ROCm 6.2 compiler not fully supporting gfx12 when building CK with INSTANCES_ONLY |
| [pull_request #1450](https://github.com/ROCm/composable_kernel/pull/1450) | closed | available | Remove OOB Check |
| [pull_request #1457](https://github.com/ROCm/composable_kernel/pull/1457) | merged | available | Fix bug with n block id calculation in DeviceGroupedConvXdlCShuffle |
| [pull_request #1461](https://github.com/ROCm/composable_kernel/pull/1461) | merged | available | Fix compilation errors with libc++ |
| [pull_request #1476](https://github.com/ROCm/composable_kernel/pull/1476) | merged | available | Convert MIOpen driver to ckProfiler script typos fix |
| [pull_request #1478](https://github.com/ROCm/composable_kernel/pull/1478) | merged | available | fix the build errors with clang20 |
| [pull_request #1485](https://github.com/ROCm/composable_kernel/pull/1485) | merged | available | fix codegen rtc lib build issue |
| [pull_request #1492](https://github.com/ROCm/composable_kernel/pull/1492) | merged | available | Moficiation to fix this issue "threadwise_tensor_slice_transfer_v5r1 issue #1279" |
| [pull_request #1501](https://github.com/ROCm/composable_kernel/pull/1501) | merged | available | Fix the unsupported scenario of Ali TestGemmUniversal |
| [pull_request #1503](https://github.com/ROCm/composable_kernel/pull/1503) | closed | available | Codegen filesystem fix |
| [pull_request #1530](https://github.com/ROCm/composable_kernel/pull/1530) | merged | available | [CK_TILE] Fix compiler related FA bwd issues |
| [pull_request #1533](https://github.com/ROCm/composable_kernel/pull/1533) | merged | available | Fix compilation errors with Clang20.0. |
| [pull_request #1536](https://github.com/ROCm/composable_kernel/pull/1536) | merged | available | Fix build logic using GRU_ARCHS. |
| [pull_request #1544](https://github.com/ROCm/composable_kernel/pull/1544) | merged | available | Fix compilation errors generated by forthcoming Clang changes |
| [pull_request #1545](https://github.com/ROCm/composable_kernel/pull/1545) | merged | available | Fix grouped gemm check to avoid overflow |
| [pull_request #1548](https://github.com/ROCm/composable_kernel/pull/1548) | merged | available | [CK_TILE] Update example README files & fix script compatibility issue |
| [pull_request #1550](https://github.com/ROCm/composable_kernel/pull/1550) | merged | available | [CK_TILE] Fix conv param multiple definition |
| [pull_request #1553](https://github.com/ROCm/composable_kernel/pull/1553) | merged | available | [CK_TILE] Fix 'sh' command compatibility of smoke_test_fwd.sh |
| [pull_request #1554](https://github.com/ROCm/composable_kernel/pull/1554) | merged | available | Fixes small memory leak from missing hipEventDestroy |
| [pull_request #1555](https://github.com/ROCm/composable_kernel/pull/1555) | closed | available | Fixes small memory leak in kernel launch code |
| [pull_request #1559](https://github.com/ROCm/composable_kernel/pull/1559) | merged | available | Fix gemm streamk v3 example |
| [pull_request #1561](https://github.com/ROCm/composable_kernel/pull/1561) | merged | available | fix the target selection logic |
| [pull_request #1562](https://github.com/ROCm/composable_kernel/pull/1562) | closed | available | Grouped gemm fixes |
| [pull_request #1576](https://github.com/ROCm/composable_kernel/pull/1576) | merged | available | Update default stride |
| [pull_request #1583](https://github.com/ROCm/composable_kernel/pull/1583) | merged | available | Fix layernorm F16 type in ckProfiler |
| [pull_request #1595](https://github.com/ROCm/composable_kernel/pull/1595) | merged | available | fix the logic of enabling XDL and WMMA instances |
| [pull_request #1597](https://github.com/ROCm/composable_kernel/pull/1597) | merged | available | hot_fix epsilon pos |
| [pull_request #1598](https://github.com/ROCm/composable_kernel/pull/1598) | closed | available | Hot fix ln precision rounding |
| [pull_request #1601](https://github.com/ROCm/composable_kernel/pull/1601) | closed | available | Ck tile gemm fixes |
| [pull_request #1606](https://github.com/ROCm/composable_kernel/pull/1606) | merged | available | fix compilation errors for gfx12 with clang20 |
| [pull_request #1612](https://github.com/ROCm/composable_kernel/pull/1612) | merged | available | [HOTFIX] fix ci fail |
| [pull_request #1613](https://github.com/ROCm/composable_kernel/pull/1613) | closed | available | fix clang format |
| [pull_request #1618](https://github.com/ROCm/composable_kernel/pull/1618) | merged | available | Generic threshold calculation after merge fixes |
| [pull_request #1620](https://github.com/ROCm/composable_kernel/pull/1620) | merged | available | [layernorm] hot fix |
| [pull_request #1649](https://github.com/ROCm/composable_kernel/pull/1649) | merged | available | [CK_TILE] Fix fmha fwd splitkv block table read out-of-bound  |
| [pull_request #1650](https://github.com/ROCm/composable_kernel/pull/1650) | merged | available | [CK_TILE] add more stride for layernorm to support un-continuous Tensor |
| [pull_request #1651](https://github.com/ROCm/composable_kernel/pull/1651) | merged | available | [CK Tile] Improve the Layout, Padding, and Alignment features of CK Tile GEMM |
| [pull_request #1657](https://github.com/ROCm/composable_kernel/pull/1657) | merged | available | [Ck_tile] hot fix, fix rpcf param setting err |
| [pull_request #1662](https://github.com/ROCm/composable_kernel/pull/1662) | merged | available | fix clang format |
| [pull_request #1666](https://github.com/ROCm/composable_kernel/pull/1666) | merged | available | Fix example_convnd_fwd_max_xdl_int8 failures on MI300 |
| [pull_request #1680](https://github.com/ROCm/composable_kernel/pull/1680) | merged | available | [ckProfiler] Fix a bug about F8GEMM in ckProfiler on gfx94 |
| [pull_request #1685](https://github.com/ROCm/composable_kernel/pull/1685) | merged | available | fix path of ninjatracing |
| [pull_request #1688](https://github.com/ROCm/composable_kernel/pull/1688) | merged | available | [CK_TILE] Fix incorrect computation of group mode PagedAttention |
| [pull_request #1689](https://github.com/ROCm/composable_kernel/pull/1689) | merged | available | [CK_TILE] Fix fMHA fwd MakeKargs() compilation errors |
| [pull_request #1694](https://github.com/ROCm/composable_kernel/pull/1694) | closed | available | Fix PR1676  |
| [pull_request #1704](https://github.com/ROCm/composable_kernel/pull/1704) | merged | available | [CK TILE] Fix universal gemm template keywords |
| [pull_request #1740](https://github.com/ROCm/composable_kernel/pull/1740) | merged | available | Fix codegen tests on ubuntu22. |
| [pull_request #1742](https://github.com/ROCm/composable_kernel/pull/1742) | merged | available | Ck tile/smoothquant out stride |
| [pull_request #1756](https://github.com/ROCm/composable_kernel/pull/1756) | merged | available | CK-Tile Grouped GEMM refactor and post PR fixes |
| [pull_request #1764](https://github.com/ROCm/composable_kernel/pull/1764) | merged | available | fix: preprocessor directives logic error if/else |
| [pull_request #1766](https://github.com/ROCm/composable_kernel/pull/1766) | merged | available | fix profiler_grouped_gemm |
| [pull_request #1768](https://github.com/ROCm/composable_kernel/pull/1768) | merged | available | hot-fix missing flags |
| [pull_request #1769](https://github.com/ROCm/composable_kernel/pull/1769) | merged | available | fix typo for CK_USE_OCP_FP8 |
| [pull_request #1775](https://github.com/ROCm/composable_kernel/pull/1775) | merged | available | [CK_TILE] Fix fmha fwd splitkv codegen error |
| [pull_request #1790](https://github.com/ROCm/composable_kernel/pull/1790) | merged | available | Fix universal gemm profiler for pk_i4_t |
| [pull_request #1796](https://github.com/ROCm/composable_kernel/pull/1796) | merged | available | Fix parsing instances for pt inductor |
| [pull_request #1803](https://github.com/ROCm/composable_kernel/pull/1803) | closed | available | updated int4_pr_debug |
| [pull_request #1808](https://github.com/ROCm/composable_kernel/pull/1808) | merged | available | [CK_TILE] Fix mock token id, support g1u1/g1u0 through same inline code block |
| [pull_request #1818](https://github.com/ROCm/composable_kernel/pull/1818) | merged | available | Fix and optimize dynamic unary elementwise |
| [pull_request #1819](https://github.com/ROCm/composable_kernel/pull/1819) | merged | available | Implementing Test Filters for Smoke and Regression Tests |
| [pull_request #1820](https://github.com/ROCm/composable_kernel/pull/1820) | merged | available | fix a bug for int4 scale weight only kernel |
| [pull_request #1851](https://github.com/ROCm/composable_kernel/pull/1851) | merged | available | Fix ck_tile gemm benchmarking scripts |
| [pull_request #1854](https://github.com/ROCm/composable_kernel/pull/1854) | merged | available | Fix pk_int4 cast and add pk_int4 dtype in ck tile |
| [pull_request #1858](https://github.com/ROCm/composable_kernel/pull/1858) | merged | available | Fix duplication of pk_add_f16 symbols |
| [pull_request #1866](https://github.com/ROCm/composable_kernel/pull/1866) | merged | available | Fix for Unsupported Input Shapes/Sizes in Stream-K GEMM -  BF16/FP16  |
| [pull_request #1867](https://github.com/ROCm/composable_kernel/pull/1867) | merged | available | CK Tile - small fix to hotloop scheduler & KPack value. |
| [pull_request #1868](https://github.com/ROCm/composable_kernel/pull/1868) | closed | file_patches_available | Ck flex - accuracy fix for pre_softmax operator |
| [issue #1870](https://github.com/ROCm/composable_kernel/issues/1870) | closed | discussion | Post merge PR1845 fixes. |
| [pull_request #1871](https://github.com/ROCm/composable_kernel/pull/1871) | merged | available | Fix KPack and enable existing instances on gfx950 |
| [pull_request #1888](https://github.com/ROCm/composable_kernel/pull/1888) | merged | available | Tiny Fix |
| [pull_request #1891](https://github.com/ROCm/composable_kernel/pull/1891) | merged | available | Fix test_gemm_universal test_grouped_convnd_fwd and example_gemm_xdl_streamk on gfx950 |
| [pull_request #1900](https://github.com/ROCm/composable_kernel/pull/1900) | merged | available | fix nswizzle = true |
| [pull_request #1904](https://github.com/ROCm/composable_kernel/pull/1904) | merged | available | Fix build for gfx950 |
| [pull_request #1914](https://github.com/ROCm/composable_kernel/pull/1914) | closed | available | Fix batched transpose |
| [pull_request #1922](https://github.com/ROCm/composable_kernel/pull/1922) | closed | available | quick fix for the develop branch |
| [pull_request #1923](https://github.com/ROCm/composable_kernel/pull/1923) | merged | available | MIGraphX hipRTC fix |
| [pull_request #1924](https://github.com/ROCm/composable_kernel/pull/1924) | merged | available | [CK TILE] Fix double lds in ck tile gemm |
| [pull_request #1925](https://github.com/ROCm/composable_kernel/pull/1925) | merged | available | Fix launch error handling |
| [issue #1928](https://github.com/ROCm/composable_kernel/issues/1928) | closed | discussion | [Issue]:  in gemm_basic example, throw std::runtime_error() hangs with non-supported arg shape |
| [pull_request #1930](https://github.com/ROCm/composable_kernel/pull/1930) | merged | available | Fix typo: Missing _ in __HIPCC__ |
| [pull_request #1931](https://github.com/ROCm/composable_kernel/pull/1931) | closed | available | Fix typo: v_offset used in initialization of v_offset |
| [pull_request #1934](https://github.com/ROCm/composable_kernel/pull/1934) | merged | available | [CK TILE] Fix KIterPerInnerLoop for block gemm. |
| [pull_request #1938](https://github.com/ROCm/composable_kernel/pull/1938) | closed | available | Fix set_slice_tile API and sequence hisogram function |
| [pull_request #1943](https://github.com/ROCm/composable_kernel/pull/1943) | closed | available | Fix binary_inf in NumericLimits<float> |
| [pull_request #1951](https://github.com/ROCm/composable_kernel/pull/1951) | merged | available | Fix typo: v_offset used in initialization of v_offset |
| [pull_request #1956](https://github.com/ROCm/composable_kernel/pull/1956) | merged | available | Small fix on the a8w8 pipeline |
| [pull_request #1972](https://github.com/ROCm/composable_kernel/pull/1972) | merged | available | ck_moe: fix useless code and remove usless oob |
| [pull_request #1979](https://github.com/ROCm/composable_kernel/pull/1979) | merged | available | Ck moe hot fix |
| [pull_request #1988](https://github.com/ROCm/composable_kernel/pull/1988) | merged | available | fix ck_tile/basic_gemm build error |
| [pull_request #2002](https://github.com/ROCm/composable_kernel/pull/2002) | merged | available | Fix compile errors on Windows and Linux |
| [pull_request #2004](https://github.com/ROCm/composable_kernel/pull/2004) | merged | available | Fix split N for large images in groupd conv fwd |
| [pull_request #2007](https://github.com/ROCm/composable_kernel/pull/2007) | merged | available | Fix A/B lds transform |
| [pull_request #2012](https://github.com/ROCm/composable_kernel/pull/2012) | merged | available | Fix Windows build. |
| [pull_request #2021](https://github.com/ROCm/composable_kernel/pull/2021) | merged | available | fix clang format |
| [pull_request #2025](https://github.com/ROCm/composable_kernel/pull/2025) | merged | available | hotfix fix sorting int64 |
| [pull_request #2031](https://github.com/ROCm/composable_kernel/pull/2031) | merged | available | Fix gemm universal and grouped_conv_fwd test failures on gfx950 |
| [pull_request #2034](https://github.com/ROCm/composable_kernel/pull/2034) | merged | available | [CK_TILE] Fix GEMM Memory Pipeline |
| [pull_request #2038](https://github.com/ROCm/composable_kernel/pull/2038) | merged | available | Grouped conv fwd v3 fix for SplitN an G > 1 |
| [pull_request #2042](https://github.com/ROCm/composable_kernel/pull/2042) | merged | available | fix fp8 16x16 |
| [pull_request #2044](https://github.com/ROCm/composable_kernel/pull/2044) | merged | available | CkProfiler StreamK GemmUniversal Fix and Split Gemm_universal Test  |
| [pull_request #2045](https://github.com/ROCm/composable_kernel/pull/2045) | merged | available | fix no quant case |
| [pull_request #2050](https://github.com/ROCm/composable_kernel/pull/2050) | merged | available | Fix a couple of CI issues. |
| [pull_request #2052](https://github.com/ROCm/composable_kernel/pull/2052) | merged | available | fix codegen issues |
| [pull_request #2054](https://github.com/ROCm/composable_kernel/pull/2054) | merged | available | Revert "CkProfiler StreamK GemmUniversal Fix and Split Gemm_universal Test " |
| [pull_request #2070](https://github.com/ROCm/composable_kernel/pull/2070) | merged | available | CkProfiler StreamK GemmUniversal Fix and Split Gemm_universal Test Redo PR #2044 |
| [pull_request #2075](https://github.com/ROCm/composable_kernel/pull/2075) | merged | available | CK pk_i4_t test failures fix |
| [pull_request #2077](https://github.com/ROCm/composable_kernel/pull/2077) | merged | available | Fix build issues for multiple targets. |
| [pull_request #2095](https://github.com/ROCm/composable_kernel/pull/2095) | closed | available | fix splitkv compiler issue since lse is used to select kernel instances |
| [pull_request #2098](https://github.com/ROCm/composable_kernel/pull/2098) | closed | available | fix for basic gemm UseStructuredSparsity |
| [pull_request #2099](https://github.com/ROCm/composable_kernel/pull/2099) | closed | available | Floating Point Exception Error Fix Streamk 1-Tile Selection  |
| [pull_request #2101](https://github.com/ROCm/composable_kernel/pull/2101) | merged | available | Floating Point Exception Error fix for Streamk GEMM Kernel  |
| [pull_request #2102](https://github.com/ROCm/composable_kernel/pull/2102) | merged | available | GEMM Multiply Multiply Fix |
| [pull_request #2104](https://github.com/ROCm/composable_kernel/pull/2104) | merged | available | fix CI build fail |
| [pull_request #2105](https://github.com/ROCm/composable_kernel/pull/2105) | closed | available | fix pk_i4_v3 tests failures in Unbuntu env. |
| [pull_request #2106](https://github.com/ROCm/composable_kernel/pull/2106) | merged | available | fix daily gfx942 build |
| [issue #2107](https://github.com/ROCm/composable_kernel/issues/2107) | closed | discussion | MidLargeM Test Case Failure for StreamK GEMM bf16/fp16/fp8 |
| [pull_request #2109](https://github.com/ROCm/composable_kernel/pull/2109) | closed | available | fix tile_example_gemm_basic example compiling error |
| [pull_request #2117](https://github.com/ROCm/composable_kernel/pull/2117) | merged | available | Fix failure in test_batched_gemm_softmax_gemm_permute for lower resource devices |
| [pull_request #2122](https://github.com/ROCm/composable_kernel/pull/2122) | merged | available | fix moe pipeline and change to compute tile |
| [pull_request #2129](https://github.com/ROCm/composable_kernel/pull/2129) | merged | available | [CK_TILE] Fix FP8 Host Conversion & Fix Compile Options |
| [pull_request #2138](https://github.com/ROCm/composable_kernel/pull/2138) | merged | available | [CK Tile] Fix the numerical issue for MFMA 16x16x128 for FP8 |
| [pull_request #2139](https://github.com/ROCm/composable_kernel/pull/2139) | merged | available | fix moe i4 example bug |
| [pull_request #2145](https://github.com/ROCm/composable_kernel/pull/2145) | merged | available | Stream-K Reduction option as Runtime parameter and Compilation Error Fix (SK- Reduction) |
| [pull_request #2164](https://github.com/ROCm/composable_kernel/pull/2164) | merged | available | [LWPCK-2957] fix moe gemm2 for gfx950 |
| [pull_request #2167](https://github.com/ROCm/composable_kernel/pull/2167) | merged | available | [CK_TILE] fix for default epilogue |
| [pull_request #2173](https://github.com/ROCm/composable_kernel/pull/2173) | merged | available | Fix grouped conv bwd data tests on gfx950 |
| [pull_request #2190](https://github.com/ROCm/composable_kernel/pull/2190) | merged | available | fix moe sorting build fail |
| [pull_request #2194](https://github.com/ROCm/composable_kernel/pull/2194) | merged | available | Narrowing error fix for codegen compilation |
| [pull_request #2195](https://github.com/ROCm/composable_kernel/pull/2195) | merged | available | [CK_TILE] Fix fMHA forward batch_prefill kernel codegen errors |
| [pull_request #2203](https://github.com/ROCm/composable_kernel/pull/2203) | merged | available | Fix example_grouped_gemm_multiple_d_xdl_fp16 on gfx950 |
| [pull_request #2207](https://github.com/ROCm/composable_kernel/pull/2207) | merged | available | Fix 11_add_rmsnorm2d_rdquant |
| [pull_request #2226](https://github.com/ROCm/composable_kernel/pull/2226) | merged | available | Fix grid size calc for grouped conv bwd wei |
| [pull_request #2228](https://github.com/ROCm/composable_kernel/pull/2228) | merged | available | fix the buffer intrinsic names for clang >=20 |
| [pull_request #2232](https://github.com/ROCm/composable_kernel/pull/2232) | merged | available | [CK_TILE] Fix in set_slice_tile |
| [pull_request #2243](https://github.com/ROCm/composable_kernel/pull/2243) | merged | available | [CK_TILE] fix build error in tile_add_rmsnorm2d_rdquant_fwd |
| [pull_request #2254](https://github.com/ROCm/composable_kernel/pull/2254) | merged | available | [Tile Engine] Fix type hint |
| [pull_request #2257](https://github.com/ROCm/composable_kernel/pull/2257) | merged | available | Rotating buffer PR CI fix |
| [pull_request #2262](https://github.com/ROCm/composable_kernel/pull/2262) | merged | available | [CK_Tile] Fix gemm kernel for 4,64,16 and 64,4,16 warp tile sizes |
| [pull_request #2268](https://github.com/ROCm/composable_kernel/pull/2268) | merged | available | Add 0 as an acceptable arguement for strides in CK GEMM example (Issue 2037) |
| [pull_request #2277](https://github.com/ROCm/composable_kernel/pull/2277) | merged | available | Fix argument order for calls to profile_batched_gemm_impl() |
| [pull_request #2279](https://github.com/ROCm/composable_kernel/pull/2279) | merged | available | Add Clamp/Relu bf16/fp16 fixes |
| [pull_request #2285](https://github.com/ROCm/composable_kernel/pull/2285) | merged | available | Fix fmha fwd precision issue on MI3XX series |
| [pull_request #2302](https://github.com/ROCm/composable_kernel/pull/2302) | merged | available | [CK_Tile] fix flatmm kernel for bigger size for fp16 datatype |
| [pull_request #2309](https://github.com/ROCm/composable_kernel/pull/2309) | closed | available | Add missing includes to fix build |
| [pull_request #2310](https://github.com/ROCm/composable_kernel/pull/2310) | closed | available | Add missing includes to fix build |
| [pull_request #2314](https://github.com/ROCm/composable_kernel/pull/2314) | closed | available | fix fmha regression |
| [pull_request #2315](https://github.com/ROCm/composable_kernel/pull/2315) | merged | available | [CK_TILE] hot fix with remod.py |
| [pull_request #2321](https://github.com/ROCm/composable_kernel/pull/2321) | merged | available | fix headers |
| [pull_request #2324](https://github.com/ROCm/composable_kernel/pull/2324) | closed | available | Add dummy WarpGemmMfma_f32_32x32x8_fp8_fp8 to fix gemm_universal failure with memory pipeline (issue: #1963) |
| [pull_request #2325](https://github.com/ROCm/composable_kernel/pull/2325) | merged | available | Fix amd_ck_fp8.hpp macro definitions |
| [pull_request #2326](https://github.com/ROCm/composable_kernel/pull/2326) | merged | available | Fix on the MFMA instruction of the 16x16x32 for bf8 |
| [pull_request #2339](https://github.com/ROCm/composable_kernel/pull/2339) | merged | available | fix moe i4 bug from aiter |
| [pull_request #2344](https://github.com/ROCm/composable_kernel/pull/2344) | closed | available | Fix recent changes of universal_gemm in tile_engine |
| [pull_request #2345](https://github.com/ROCm/composable_kernel/pull/2345) | closed | available | fix(gemm_universal): fixes minor gemm universal typo introduced in #2219 |
| [pull_request #2346](https://github.com/ROCm/composable_kernel/pull/2346) | merged | available | Fix direct lds load for gfx950 and clang20 |
| [pull_request #2349](https://github.com/ROCm/composable_kernel/pull/2349) | merged | available | Fix the Flatmm Error & remove the tqdm dependency |
| [pull_request #2351](https://github.com/ROCm/composable_kernel/pull/2351) | merged | available | Fix Add in dynamic buffer for fp32/i8 |
| [pull_request #2352](https://github.com/ROCm/composable_kernel/pull/2352) | merged | available | Revert "Fix the Flatmm Error & remove the tqdm dependency" |
| [pull_request #2353](https://github.com/ROCm/composable_kernel/pull/2353) | closed | available | FIX (BASIC GEMM): Minor changes in traits and the pipeline to run basic_gemm |
| [pull_request #2356](https://github.com/ROCm/composable_kernel/pull/2356) | merged | available | Fix the CK Tile related operators |
| [pull_request #2358](https://github.com/ROCm/composable_kernel/pull/2358) | merged | available | Fix default epilogue  |
| [pull_request #2363](https://github.com/ROCm/composable_kernel/pull/2363) | closed | available | fix(install_precommit.sh): for docker containers with ub24.04+ |
| [pull_request #2364](https://github.com/ROCm/composable_kernel/pull/2364) | merged | available | Revert "Fix default epilogue " |
| [pull_request #2367](https://github.com/ROCm/composable_kernel/pull/2367) | merged | available | Reland fix default epilogue |
| [pull_request #2369](https://github.com/ROCm/composable_kernel/pull/2369) | merged | available | [CK TILE] Fix FA build filter |
| [pull_request #2371](https://github.com/ROCm/composable_kernel/pull/2371) | closed | available | A workaround for the case that get_slice_tile() doesn't work. |
| [pull_request #2378](https://github.com/ROCm/composable_kernel/pull/2378) | merged | available | Fix the MI350 CI with OCP FP8 |
| [pull_request #2383](https://github.com/ROCm/composable_kernel/pull/2383) | merged | available | Fix build error when building with MIOPEN_REQ_LIBS_ONLY=ON |
| [pull_request #2388](https://github.com/ROCm/composable_kernel/pull/2388) | merged | available | [CK_TILE] Fix compilation errors introduced in #2320, #2219 and #2214 |
| [pull_request #2391](https://github.com/ROCm/composable_kernel/pull/2391) | merged | available | Huaiguxu/moe fp8 pertoken scale fix |
| [pull_request #2393](https://github.com/ROCm/composable_kernel/pull/2393) | merged | available | [CK_TILE] Fix unmatched K size of WarpGemmMfmaBf16Bf16F32M16N16K32TransposedCDistribution on gfx950 |
| [pull_request #2404](https://github.com/ROCm/composable_kernel/pull/2404) | merged | available | Fixing Debug build |
| [pull_request #2407](https://github.com/ROCm/composable_kernel/pull/2407) | closed | available | Fix ignored args in kernel_batched_gemm_wmma_cshuffle_v3() |
| [pull_request #2409](https://github.com/ROCm/composable_kernel/pull/2409) | merged | available | [CK_TILE] Enhance RMSNorm Accuracy: New Pipeline Pass for Selectable Implementation |
| [pull_request #2412](https://github.com/ROCm/composable_kernel/pull/2412) | merged | available | fix the buffer intrinsic names for clang >=20 (cherry-pick 8146e47) |
| [pull_request #2414](https://github.com/ROCm/composable_kernel/pull/2414) | merged | available | fix ck moe weight index out of range |
| [pull_request #2415](https://github.com/ROCm/composable_kernel/pull/2415) | merged | available | Fix return value bug that drops minus sign in some cases. |
| [pull_request #2432](https://github.com/ROCm/composable_kernel/pull/2432) | closed | available | FIX (Pipeline): Minor changes in pipelines policy: v4, v5, v1 |
| [pull_request #2437](https://github.com/ROCm/composable_kernel/pull/2437) | merged | available | fix KPerBlock = 64 a8w8 bpreshuffle gemm build fail in gfx950 |
| [pull_request #2439](https://github.com/ROCm/composable_kernel/pull/2439) | closed | available | format fix |
| [pull_request #2440](https://github.com/ROCm/composable_kernel/pull/2440) | closed | available | Revert "fix KPerBlock = 64 a8w8 bpreshulle gemm build fail in gfx950" |
| [pull_request #2444](https://github.com/ROCm/composable_kernel/pull/2444) | closed | available | Fixing buildx error on CI |
| [pull_request #2445](https://github.com/ROCm/composable_kernel/pull/2445) | merged | available | Fix clang-format issues |
| [pull_request #2448](https://github.com/ROCm/composable_kernel/pull/2448) | merged | available | fix(precommit_install): fix bug for dos2unix \|\| clang-format not found |
| [pull_request #2456](https://github.com/ROCm/composable_kernel/pull/2456) | merged | available | Fix build errors on windows |
| [pull_request #2460](https://github.com/ROCm/composable_kernel/pull/2460) | closed | available | Qlin/fix build eror |
| [pull_request #2464](https://github.com/ROCm/composable_kernel/pull/2464) | merged | available | Fix compilation errors with clang20 |
| [pull_request #2471](https://github.com/ROCm/composable_kernel/pull/2471) | merged | available | Add templates for fp16 and unsigned short atomic add to fix FBGEMM builds. |
| [pull_request #2474](https://github.com/ROCm/composable_kernel/pull/2474) | merged | available | Revert "Add templates for fp16 and unsigned short atomic add to fix FBGEMM builds." |
| [pull_request #2476](https://github.com/ROCm/composable_kernel/pull/2476) | merged | available | Fix blockscale fp8 gemm examples |
| [pull_request #2477](https://github.com/ROCm/composable_kernel/pull/2477) | closed | available | Fix linking issue atomicadd |
| [pull_request #2478](https://github.com/ROCm/composable_kernel/pull/2478) | closed | available | [FIX] BWD grouped convolution weight returns incorrect results for Filter1x1Stride1Pad0 when K or C is even. |
| [pull_request #2485](https://github.com/ROCm/composable_kernel/pull/2485) | closed | available | Fix dQ NaN issue for all v3 kernels and support hd192 group attention |
| [pull_request #2486](https://github.com/ROCm/composable_kernel/pull/2486) | merged | available | Fixes in build script for its usage with Tile Engine |
| [pull_request #2490](https://github.com/ROCm/composable_kernel/pull/2490) | merged | available | [CK_TILE] fix mfma32x32 dispatch |
| [pull_request #2494](https://github.com/ROCm/composable_kernel/pull/2494) | closed | available | fix some bug in test_copy and print debug msg. |
| [pull_request #2500](https://github.com/ROCm/composable_kernel/pull/2500) | closed | available | Fix the gemm basic |
| [pull_request #2509](https://github.com/ROCm/composable_kernel/pull/2509) | merged | available | fix async copytest bug |
| [pull_request #2511](https://github.com/ROCm/composable_kernel/pull/2511) | merged | available | FA bwd asm oob nan issue fix |
| [pull_request #2515](https://github.com/ROCm/composable_kernel/pull/2515) | merged | available | [CK_Tile] Numerical error fix for weight_preshuffle Gemm |
| [pull_request #2517](https://github.com/ROCm/composable_kernel/pull/2517) | merged | available | Fix minor typo in cktile-layout-enable PR |
| [pull_request #2521](https://github.com/ROCm/composable_kernel/pull/2521) | merged | available | FIX (CI-clang-format): Apply clang-format |
| [pull_request #2525](https://github.com/ROCm/composable_kernel/pull/2525) | merged | available | [CK_TILE] Fix tile_example_moe_sorting broke in #2436 |
| [pull_request #2530](https://github.com/ROCm/composable_kernel/pull/2530) | merged | available | fix(cmake-dev): cmake dev script works with non bash shells |
| [pull_request #2538](https://github.com/ROCm/composable_kernel/pull/2538) | closed | available | [cmake] Fix add_instance_library: Use relative paths in certain circumstances |
| [pull_request #2540](https://github.com/ROCm/composable_kernel/pull/2540) | merged | available | [CK_TILE] Correct BlockWarps calculation and fix smoke-test in rmsnorm |
| [pull_request #2541](https://github.com/ROCm/composable_kernel/pull/2541) | merged | available | Fix swa condition in bwd_api |
| [issue #2547](https://github.com/ROCm/composable_kernel/issues/2547) | closed | discussion | [Issue]: faulty CK build instructions in step 3 results in cmake generating temp files in source tree |
| [issue #2548](https://github.com/ROCm/composable_kernel/issues/2548) | closed | discussion | [Issue]: faulty cmake instructions leads to unbounded number of processes, OOM and container exit |
| [pull_request #2554](https://github.com/ROCm/composable_kernel/pull/2554) | merged | available | [CK Tile] Fix building issue on RHEL8 |
| [pull_request #2560](https://github.com/ROCm/composable_kernel/pull/2560) | merged | available | Fix the issue: Missing kernel on gfx950  |
| [pull_request #2565](https://github.com/ROCm/composable_kernel/pull/2565) | merged | available | Fixing 0ms and inf GB/s issue in img2col |
| [pull_request #2567](https://github.com/ROCm/composable_kernel/pull/2567) | merged | available | Fix clang format |
| [pull_request #2569](https://github.com/ROCm/composable_kernel/pull/2569) | closed | file_patches_available | Fix Direct Load LDS usage in CK Tile gfx950  |
| [pull_request #2570](https://github.com/ROCm/composable_kernel/pull/2570) | merged | available | fix mha bwd dbias random mismatch |
| [pull_request #2571](https://github.com/ROCm/composable_kernel/pull/2571) | merged | available | [CK_TILE] Fix UB and corner cases in f32/f16 to/from f8 conversion  |
| [pull_request #2578](https://github.com/ROCm/composable_kernel/pull/2578) | merged | available | fix the clang-format |
| [pull_request #2597](https://github.com/ROCm/composable_kernel/pull/2597) | merged | available | Fix the GFX 950 Universal GEMM |
| [pull_request #2604](https://github.com/ROCm/composable_kernel/pull/2604) | merged | available | [CI fix] remove std::format |
| [pull_request #2609](https://github.com/ROCm/composable_kernel/pull/2609) | merged | available | Fix Debug Build for ckProfiler |
| [pull_request #2611](https://github.com/ROCm/composable_kernel/pull/2611) | merged | available | Add -gsplit-dwarf flag to reduce debug section size and fix ckProfiler link errors |
| [pull_request #2614](https://github.com/ROCm/composable_kernel/pull/2614) | merged | available | fix test_mx_mfma errors |
| [pull_request #2615](https://github.com/ROCm/composable_kernel/pull/2615) | merged | available | fix build for test_ck_tile_fp8 on rhel8 |
| [pull_request #2626](https://github.com/ROCm/composable_kernel/pull/2626) | merged | available | fix split k |
| [pull_request #2627](https://github.com/ROCm/composable_kernel/pull/2627) | merged | available | [CK_TILE] Fix FMHA qr_async Causing Errors in FA |
| [pull_request #2636](https://github.com/ROCm/composable_kernel/pull/2636) | merged | available | Fix clang format after conv changes |
| [pull_request #2638](https://github.com/ROCm/composable_kernel/pull/2638) | merged | available | Mirchen/gemm blockscale wp segfault fix |
| [pull_request #2640](https://github.com/ROCm/composable_kernel/pull/2640) | merged | available | [CK_TILE] Fix wrong nan when convert e8m0 to float. |
| [pull_request #2642](https://github.com/ROCm/composable_kernel/pull/2642) | closed | available | trying to fix doxysphinx build |
| [pull_request #2644](https://github.com/ROCm/composable_kernel/pull/2644) | closed | available | Spolifroni amd/fix sphinx |
| [pull_request #2645](https://github.com/ROCm/composable_kernel/pull/2645) | closed | available | Spolifroni amd/fix sphinx |
| [pull_request #2653](https://github.com/ROCm/composable_kernel/pull/2653) | merged | available | Fix num_byte calculations to use nhead_k for K & V size |
| [pull_request #2656](https://github.com/ROCm/composable_kernel/pull/2656) | merged | available | Fixes to  "General 2D Reduction Kernel" (#2535) |
| [pull_request #2667](https://github.com/ROCm/composable_kernel/pull/2667) | merged | available | [CK_TILE]fix ck_tile's moe_sorting example in gfx11 |
| [pull_request #2668](https://github.com/ROCm/composable_kernel/pull/2668) | merged | available | FIX (CI-clang-format): Apply clang-format  |
| [pull_request #2674](https://github.com/ROCm/composable_kernel/pull/2674) | merged | available | Fix builds with mainline/staging compilers |
| [pull_request #2676](https://github.com/ROCm/composable_kernel/pull/2676) | merged | available | [CK_TILE]fix elementwise example in gfx11/12 |
| [pull_request #2677](https://github.com/ROCm/composable_kernel/pull/2677) | merged | available | Fix BatchedPrefill FMHA FWD |
| [pull_request #2680](https://github.com/ROCm/composable_kernel/pull/2680) | merged | available | Jimniu/tile_example_flatmm_basic fix |
| [pull_request #2682](https://github.com/ROCm/composable_kernel/pull/2682) | merged | available | [CK_TILE] FMHA BWD Fix Compilation with Bias |
| [pull_request #2693](https://github.com/ROCm/composable_kernel/pull/2693) | merged | available | Preshuffle Decode Prefill config fix |
| [pull_request #2695](https://github.com/ROCm/composable_kernel/pull/2695) | merged | available | [CK_TILE] Fix CI Build Error |
| [pull_request #2700](https://github.com/ROCm/composable_kernel/pull/2700) | merged | available | [CK TILE] Fix bugs in AQuant preshuffle |
| [pull_request #2706](https://github.com/ROCm/composable_kernel/pull/2706) | merged | available | Fix pk i4 v3 example test regression on gfx942 |
| [pull_request #2707](https://github.com/ROCm/composable_kernel/pull/2707) | merged | available | fix grouped gemm example when wave32 enabled |
| [pull_request #2710](https://github.com/ROCm/composable_kernel/pull/2710) | merged | available | Jimniu/ ck tile gemm stride validation |
| [pull_request #2713](https://github.com/ROCm/composable_kernel/pull/2713) | merged | available | [CK_TILE] Fix the Wrong Output Generated by Gemm Examples on GFX11/12 |
| [pull_request #2720](https://github.com/ROCm/composable_kernel/pull/2720) | merged | available | Ud fix moe sorting gfx908 |
| [pull_request #2727](https://github.com/ROCm/composable_kernel/pull/2727) | merged | available | Fix a typo in intrin_wmma_bf16_16x16x16_bf16_w32 |
| [pull_request #2728](https://github.com/ROCm/composable_kernel/pull/2728) | merged | available | [Regression] Fix CK_TILE build error in grouped_convolution, copy_basic and fused_moegemm_kernel |
| [pull_request #2737](https://github.com/ROCm/composable_kernel/pull/2737) | merged | available | fix(gemm_universal): define CK_TILE_USE_WMMA with default value... |
| [pull_request #2742](https://github.com/ROCm/composable_kernel/pull/2742) | merged | available | Fix splitk autodeduce for grouped conv bwd weight |
| [pull_request #2749](https://github.com/ROCm/composable_kernel/pull/2749) | merged | available | Fix merge mfma_wmma (part 1) regression |
| [pull_request #2751](https://github.com/ROCm/composable_kernel/pull/2751) | merged | available | Adding fix for the gfx908 to the GEMM MFMA implementaitons of WarpGem… |
| [pull_request #2753](https://github.com/ROCm/composable_kernel/pull/2753) | merged | available | [CK TILE GEMM] Fix a merge conflict |
| [pull_request #2762](https://github.com/ROCm/composable_kernel/pull/2762) | merged | available | [CK TILE] Fix naming typo in FMHA Fwd |
| [pull_request #2765](https://github.com/ROCm/composable_kernel/pull/2765) | merged | available | [CK_TILE] Fix fmha_fwd_v3() Default2DEpilogue usage |
| [pull_request #2767](https://github.com/ROCm/composable_kernel/pull/2767) | merged | available | Fix typo in profiler/include/profiler/profile_gemm_blockscale_wp_impl.hpp |
| [pull_request #2768](https://github.com/ROCm/composable_kernel/pull/2768) | merged | available | Fix CI due to formatting problem |
| [pull_request #2769](https://github.com/ROCm/composable_kernel/pull/2769) | merged | available | [CK_TILE] Fixing Type Conversions in PassThroughPack8 |
| [pull_request #2770](https://github.com/ROCm/composable_kernel/pull/2770) | merged | available | Fixing python backward compatibility issue in benchmarking script. |
| [pull_request #2771](https://github.com/ROCm/composable_kernel/pull/2771) | merged | available | Fix mha prefill |
| [pull_request #2772](https://github.com/ROCm/composable_kernel/pull/2772) | merged | available | [CK TILE GEMM] Fix Gemm AQuant gfx950 building issues |
| [pull_request #2777](https://github.com/ROCm/composable_kernel/pull/2777) | merged | available | [CK Tile] Fix building grouped conv examples in CK Tile |
| [pull_request #2782](https://github.com/ROCm/composable_kernel/pull/2782) | merged | available | Fix latest AITER failure and add more AITER tests in CK CI. |
| [pull_request #2783](https://github.com/ROCm/composable_kernel/pull/2783) | closed | available | [FIX] fmha_bwd on gfx950 |
| [pull_request #2784](https://github.com/ROCm/composable_kernel/pull/2784) | merged | available | [FIX] fix on fmha_bwd |
| [pull_request #2789](https://github.com/ROCm/composable_kernel/pull/2789) | merged | available | Fix build breaks in the elementwise examples |
| [pull_request #2790](https://github.com/ROCm/composable_kernel/pull/2790) | merged | available | [CK_TILE] Fix flatmm on gfx11 and gfx12 |
| [pull_request #2791](https://github.com/ROCm/composable_kernel/pull/2791) | merged | available | Fixing tile engine tests after recent refactoring. |
| [pull_request #2794](https://github.com/ROCm/composable_kernel/pull/2794) | merged | available | Fixing path for tile engine tests. |
| [pull_request #2795](https://github.com/ROCm/composable_kernel/pull/2795) | merged | available | [CK_TILE] Refine Generic2dBlockShape to fix ck_tile example 2,10,11,14 on rdna3 and 4 |
| [pull_request #2807](https://github.com/ROCm/composable_kernel/pull/2807) | merged | available | fix(copyright header): add header to missing files |
| [pull_request #2808](https://github.com/ROCm/composable_kernel/pull/2808) | merged | available | [CK_TILE] Fix example batched_gemm, grouped_gemm, gemm_multi_d, convolution on gfx11 & gfx12 |
| [pull_request #2809](https://github.com/ROCm/composable_kernel/pull/2809) | merged | available | [CK_TILE] Fix kname & typo in FMHA BWD |
| [pull_request #2810](https://github.com/ROCm/composable_kernel/pull/2810) | merged | available | [CK_TILE] fix example reduces, permute and elementwise on gfx11 & gfx12 |
| [pull_request #2813](https://github.com/ROCm/composable_kernel/pull/2813) | merged | available | [CK-Tile] Fix quant example code |
| [pull_request #2814](https://github.com/ROCm/composable_kernel/pull/2814) | closed | available | [CK] Fix build error in example_gemm_mx |
| [pull_request #2816](https://github.com/ROCm/composable_kernel/pull/2816) | merged | available | Fix multiple Ds |
| [pull_request #2819](https://github.com/ROCm/composable_kernel/pull/2819) | merged | available | [CK TILE GEMM] Fixed the regression issue with transpose C in Quant Gemm |
| [pull_request #2820](https://github.com/ROCm/composable_kernel/pull/2820) | merged | available | [CK_TILE] fix bug when iperm =0 in fmha fwd |
| [pull_request #2831](https://github.com/ROCm/composable_kernel/pull/2831) | merged | available | Add the vector load & CompV4 Fix |
| [pull_request #2837](https://github.com/ROCm/composable_kernel/pull/2837) | merged | available | [CK_TILE][REGRESSION] Correct blockSize in Generic2dBlockShape (c254f… |
| [pull_request #2840](https://github.com/ROCm/composable_kernel/pull/2840) | merged | available | [CK][Examples] - fixing grouped_conv_bwd_weight command parser. |
| [pull_request #2847](https://github.com/ROCm/composable_kernel/pull/2847) | closed | available | [FIX] Add _VectorSize to TileGemmUniversalTraits |
| [pull_request #2849](https://github.com/ROCm/composable_kernel/pull/2849) | merged | available | Fix UB caused by reinterpret_cast |
| [pull_request #2861](https://github.com/ROCm/composable_kernel/pull/2861) | closed | available | Fix broken ping pong pipeline functionality in the develop branch. |
| [pull_request #2863](https://github.com/ROCm/composable_kernel/pull/2863) | merged | available | fix(grouped_gemm): pipeline selection when tail_num varies per group and leads to numerical error |
| [pull_request #2865](https://github.com/ROCm/composable_kernel/pull/2865) | merged | available | [CK_TILE] Fix fmha bwd |
| [pull_request #2869](https://github.com/ROCm/composable_kernel/pull/2869) | merged | available | [CK_TILE] Fix batched_gemm tests for gfx950 |
| [pull_request #2876](https://github.com/ROCm/composable_kernel/pull/2876) | merged | available | [CK_TILE] FMHA Fix synchronization issues in BWD pipelines |
| [pull_request #2880](https://github.com/ROCm/composable_kernel/pull/2880) | merged | available | fix fmha fwd kernel name |
| [pull_request #2881](https://github.com/ROCm/composable_kernel/pull/2881) | merged | available | [CK_TILE] FMHA BWD Fix Decode Accuracy |
| [pull_request #2882](https://github.com/ROCm/composable_kernel/pull/2882) | closed | available | [CK_TILE] fix build error in fmha unit test |
| [pull_request #2888](https://github.com/ROCm/composable_kernel/pull/2888) | merged | available | [CK_TILE] FMHA FWD bug fix |
| [pull_request #2890](https://github.com/ROCm/composable_kernel/pull/2890) | merged | available | [CK] Fix misc issues in CK examples |
| [pull_request #2900](https://github.com/ROCm/composable_kernel/pull/2900) | merged | available | [FMHA FWD] gfx950 Accuracy enhancement & bug fix |
| [pull_request #2903](https://github.com/ROCm/composable_kernel/pull/2903) | merged | available | [CK_TILE] Fix cshuffle epilogue issue with IsLoadableTile |
| [pull_request #2911](https://github.com/ROCm/composable_kernel/pull/2911) | merged | available | Fix the gfx950 numerical errors |
| [pull_request #2912](https://github.com/ROCm/composable_kernel/pull/2912) | closed | available | Fixing sgpr minor issue |
| [pull_request #2913](https://github.com/ROCm/composable_kernel/pull/2913) | merged | available | Fix the compilation error of #2878 |
| [pull_request #2924](https://github.com/ROCm/composable_kernel/pull/2924) | merged | available | hot fix check eid range |
| [pull_request #2926](https://github.com/ROCm/composable_kernel/pull/2926) | merged | available | fix clang format |
| [pull_request #2934](https://github.com/ROCm/composable_kernel/pull/2934) | merged | available | [CK_TILE] FMHA Fix synchronization issue in FWD splitkv combine pipeline |
| [pull_request #2935](https://github.com/ROCm/composable_kernel/pull/2935) | merged | available | fix wp gemm bug when permuteN is false |
| [pull_request #2940](https://github.com/ROCm/composable_kernel/pull/2940) | merged | available | Fix timing issue in CK_TILE GEMM example |
| [pull_request #2942](https://github.com/ROCm/composable_kernel/pull/2942) | merged | available | fix:tf32:fix build fail for all supported targets |
| [pull_request #2943](https://github.com/ROCm/composable_kernel/pull/2943) | merged | available | [CK] Fix example_grouped_conv_bwd_data_xdl_fp16 with ksplit = 2 |
| [pull_request #2950](https://github.com/ROCm/composable_kernel/pull/2950) | merged | available | fix: nil performance results for gemm examples |
| [pull_request #2952](https://github.com/ROCm/composable_kernel/pull/2952) | merged | available | CI Skip and Status Checks Fix |
| [pull_request #2953](https://github.com/ROCm/composable_kernel/pull/2953) | merged | available | Remove default constructor to fix c++17 build issue |
| [pull_request #2958](https://github.com/ROCm/composable_kernel/pull/2958) | merged | available | fix build on legacy systems without cpp20 compiler |
| [pull_request #2962](https://github.com/ROCm/composable_kernel/pull/2962) | merged | available | Fix building test_fmha_bwd_fp32 on SLES15 |
| [pull_request #2967](https://github.com/ROCm/composable_kernel/pull/2967) | merged | available | fix compilation errors on RHEL8 and SLES15 |
| [pull_request #2973](https://github.com/ROCm/composable_kernel/pull/2973) | merged | available | [TheRock CI] Fixing CI for TheRock |
| [pull_request #2977](https://github.com/ROCm/composable_kernel/pull/2977) | merged | available | Sync Barrier for persistent kernel |
| [pull_request #2979](https://github.com/ROCm/composable_kernel/pull/2979) | merged | available | [CK_TILE] Fixed multi-abd GEMM test, NaN problem |
| [pull_request #2983](https://github.com/ROCm/composable_kernel/pull/2983) | merged | available | [CK_TILE] fix pk_fp4 compilation for non-gfx950 GPUs |
| [pull_request #2991](https://github.com/ROCm/composable_kernel/pull/2991) | merged | available | Fix splitK for grouped conv bwd data |
| [pull_request #2997](https://github.com/ROCm/composable_kernel/pull/2997) | closed | available | Cherry pick TF32 fix for 7.1 branch |
| [pull_request #2999](https://github.com/ROCm/composable_kernel/pull/2999) | merged | available | fix moe sorting gtest |
| [pull_request #3001](https://github.com/ROCm/composable_kernel/pull/3001) | merged | available | Fix GCC 7 CTAD compilation error in test_fmha_bwd.cpp |
| [pull_request #3003](https://github.com/ROCm/composable_kernel/pull/3003) | merged | available | [ck_tile]update s_barrier's logic in gfx12 architecture |
| [pull_request #3005](https://github.com/ROCm/composable_kernel/pull/3005) | merged | available | fix moe sorting |
| [pull_request #3031](https://github.com/ROCm/composable_kernel/pull/3031) | closed | available | Bug Fix Removing Static Checks Conditional |
| [pull_request #3036](https://github.com/ROCm/composable_kernel/pull/3036) | merged | available | [CK_TILE] Fix noreturn compiler error on gfx950 |
| [pull_request #3039](https://github.com/ROCm/composable_kernel/pull/3039) | merged | available | [CK_TILE] Fix Stream-K Validation Errors on gfx950 for BF16 |
| [pull_request #3042](https://github.com/ROCm/composable_kernel/pull/3042) | merged | available | [CK_TILE] Fix transpose_vectors for 2x2 8-bit tiles |
| [pull_request #3046](https://github.com/ROCm/composable_kernel/pull/3046) | merged | available | [CKTILE] FMHA fwd trload lse fix |
| [pull_request #3048](https://github.com/ROCm/composable_kernel/pull/3048) | merged | available | bug fix: identity value in Max and AbsMax |
| [pull_request #3058](https://github.com/ROCm/composable_kernel/pull/3058) | merged | available | fix identity value of AbsMax |
| [pull_request #3061](https://github.com/ROCm/composable_kernel/pull/3061) | merged | available | Fix race conditions in ck_tile remod |
| [pull_request #3069](https://github.com/ROCm/composable_kernel/pull/3069) | merged | available | [CK][Examples] Fixing stride issues in ck examples by workaround - By… |
| [pull_request #3072](https://github.com/ROCm/composable_kernel/pull/3072) | merged | available | Fixing Run CI Check for Changed Files |
| [pull_request #3075](https://github.com/ROCm/composable_kernel/pull/3075) | merged | available | [CK_BUILDER] old ck build fixes |
| [pull_request #3077](https://github.com/ROCm/composable_kernel/pull/3077) | merged | available | Fix reinterpret_cast UB build issue |
| [pull_request #3079](https://github.com/ROCm/composable_kernel/pull/3079) | merged | available | Fix quant scale matrix layout for block scale gemm |
| [pull_request #3096](https://github.com/ROCm/composable_kernel/pull/3096) | merged | available | [CK_BUILDER] Test and fix instance traits utils. |
| [pull_request #3099](https://github.com/ROCm/composable_kernel/pull/3099) | merged | available | Fix multi-abd tests |
| [pull_request #3103](https://github.com/ROCm/composable_kernel/pull/3103) | merged | available | Fix multiple test failures with staging compiler. |
| [pull_request #3104](https://github.com/ROCm/composable_kernel/pull/3104) | merged | available | [CK][Examples] Fix for example_grouped_gemm_multiple_d_dl_fp16 - corr… |
| [pull_request #3106](https://github.com/ROCm/composable_kernel/pull/3106) | merged | available | Fix AITER tests. |
| [pull_request #3111](https://github.com/ROCm/composable_kernel/pull/3111) | merged | available | Jenkins Failure Alert Fix |
| [pull_request #3120](https://github.com/ROCm/composable_kernel/pull/3120) | merged | available | fix: fix bug in print tile window when printing bf8/fp8 tiles |
| [pull_request #3124](https://github.com/ROCm/composable_kernel/pull/3124) | merged | available | [CK_TILE] Fix building CK Tile grouped conv fwd bias clamp example |
| [pull_request #3125](https://github.com/ROCm/composable_kernel/pull/3125) | closed | available | [CK_BUILDER] Fix building CK Builder tests |
| [pull_request #3129](https://github.com/ROCm/composable_kernel/pull/3129) | merged | available | Kabraham/fix block gemm v1 b scale |
| [pull_request #3135](https://github.com/ROCm/composable_kernel/pull/3135) | merged | available | [CK_TILE] FMHA Fix synchronization issue in FWD QR pipeline with dropout |
| [pull_request #3137](https://github.com/ROCm/composable_kernel/pull/3137) | merged | available | Fix splitk preshuffle  |
| [pull_request #3141](https://github.com/ROCm/composable_kernel/pull/3141) | merged | available | Fix Tail Handler when it equals to 1 |
| [pull_request #3148](https://github.com/ROCm/composable_kernel/pull/3148) | merged | available | Fix the blockscale 2d case |
| [pull_request #3159](https://github.com/ROCm/composable_kernel/pull/3159) | merged | available | add gfx11's barrier following SPG's reference |
| [pull_request #3164](https://github.com/ROCm/composable_kernel/pull/3164) | merged | available | Fix compilation errors with clang22. |
| [pull_request #3169](https://github.com/ROCm/composable_kernel/pull/3169) | merged | available | [CK] Allow tensors larger than 2GB in grouped conv bwd weight |
| [pull_request #3170](https://github.com/ROCm/composable_kernel/pull/3170) | merged | available | [CK] fix MX bpreshuffle gemm B grid descriptor dimension error |
| [pull_request #3175](https://github.com/ROCm/composable_kernel/pull/3175) | merged | available | [CK_Tile] fixing ambiguous shuffle definitions for preshuffle kernels |
| [pull_request #3178](https://github.com/ROCm/composable_kernel/pull/3178) | merged | available | fix ck fp4 moe static assert |
| [pull_request #3186](https://github.com/ROCm/composable_kernel/pull/3186) | merged | available | [CK_TILE] Fix block_scale gemm on gfx12 |
| [pull_request #3188](https://github.com/ROCm/composable_kernel/pull/3188) | merged | available | Fix input range of the ck tile gemm example |
| [pull_request #3191](https://github.com/ROCm/composable_kernel/pull/3191) | merged | available | Fix test_gemm_multiply_multiply_wp_xdl_fp8 on gfx950 |
| [pull_request #3195](https://github.com/ROCm/composable_kernel/pull/3195) | merged | available | fix build error |
| [pull_request #3199](https://github.com/ROCm/composable_kernel/pull/3199) | merged | available | [CK_TILE] Non-K Major from old CK to CK-Tile - fix reverted PR |
| [pull_request #3201](https://github.com/ROCm/composable_kernel/pull/3201) | merged | available | Fix AITER tests. |
| [pull_request #3222](https://github.com/ROCm/composable_kernel/pull/3222) | merged | available | [CK_BUILDER] fixes |
| [pull_request #3235](https://github.com/ROCm/composable_kernel/pull/3235) | merged | available | [CK Tile] Fix example for conv fwd + bias + clamp |
| [pull_request #3244](https://github.com/ROCm/composable_kernel/pull/3244) | merged | available | fix typo in tile_engine CI stage. |
| [pull_request #3245](https://github.com/ROCm/composable_kernel/pull/3245) | merged | available | Fix and improve the gemm quant pipeline infrastructure |
| [pull_request #3246](https://github.com/ROCm/composable_kernel/pull/3246) | closed | available | fix:bf16x3:disable some instances temporarily |
| [pull_request #3248](https://github.com/ROCm/composable_kernel/pull/3248) | merged | available | fix:bf16x3:enable all instances on gfx950 |
| [pull_request #3253](https://github.com/ROCm/composable_kernel/pull/3253) | merged | available | Fix copyright messages in experimental/builder. |
| [pull_request #3260](https://github.com/ROCm/composable_kernel/pull/3260) | merged | available | [CK_BUILDER] Fix remaining errors to be able to enable CI |
| [pull_request #3261](https://github.com/ROCm/composable_kernel/pull/3261) | closed | available | [WIP] Fix CI failed on hdim=160 |
| [pull_request #3269](https://github.com/ROCm/composable_kernel/pull/3269) | merged | available | [CK_TILE] Fix DP + 2 Tile Stream-K Validation Errors |
| [pull_request #3271](https://github.com/ROCm/composable_kernel/pull/3271) | merged | available | Fix a bug in the non-PrefillCase path of  qr_ks_vs_async_trload pipeline |
| [pull_request #3279](https://github.com/ROCm/composable_kernel/pull/3279) | merged | available | Fix batch prefill compile fail in aiter |
| [pull_request #3282](https://github.com/ROCm/composable_kernel/pull/3282) | merged | available | fix: add dynamic selection of pipelines for aquant mode |
| [pull_request #3285](https://github.com/ROCm/composable_kernel/pull/3285) | merged | available | [CK_TILE] Fix Compilation of Flatmm Examples |
| [pull_request #3305](https://github.com/ROCm/composable_kernel/pull/3305) | merged | available | Fix template parameter macros |
| [pull_request #3307](https://github.com/ROCm/composable_kernel/pull/3307) | merged | available | [CK_TILE] Fix for comp pipeline v4 |
| [pull_request #3320](https://github.com/ROCm/composable_kernel/pull/3320) | merged | available | [CK_TILE] Fix Quant GEMM build |
| [pull_request #3323](https://github.com/ROCm/composable_kernel/pull/3323) | merged | available | Fix missing copyright notices |
| [pull_request #3326](https://github.com/ROCm/composable_kernel/pull/3326) | merged | available | [CK Tile] Fix FMHA LSE calculation and potential division by zero |
| [pull_request #3333](https://github.com/ROCm/composable_kernel/pull/3333) | merged | available | [CK_BUILDER] Fix cosmetic problem with conv_description |
| [pull_request #3335](https://github.com/ROCm/composable_kernel/pull/3335) | merged | available | [CK_TILE] Fix for Moving DataTypeTraits into a Common File |
| [pull_request #3344](https://github.com/ROCm/composable_kernel/pull/3344) | merged | available | [CK_TILE] fix enforcing fixed vectorsizes for ck tile conv |
| [pull_request #3358](https://github.com/ROCm/composable_kernel/pull/3358) | merged | available | fix hipblaslt build for different architectures. |
| [pull_request #3360](https://github.com/ROCm/composable_kernel/pull/3360) | merged | available | Profile resnet layout fixes |
| [pull_request #3364](https://github.com/ROCm/composable_kernel/pull/3364) | merged | available | [CK TILE][AICK-439] Fix cshuffle epilogue wave per shuffle |
| [pull_request #3373](https://github.com/ROCm/composable_kernel/pull/3373) | merged | available | fix a16w4 moe bugs |
| [pull_request #3388](https://github.com/ROCm/composable_kernel/pull/3388) | merged | available | [CK_TILE][FMHA] Fix Python 3.8 compatibility in fmha codegen |
| [pull_request #3393](https://github.com/ROCm/composable_kernel/pull/3393) | closed | available | [CK Grouped Gemm] Fix grouped gemm split k test |
| [pull_request #3394](https://github.com/ROCm/composable_kernel/pull/3394) | merged | available | [CK_TILE] Fix some inconsistencies with OverrideBDatatype in BQuant GEMM |
| [pull_request #3396](https://github.com/ROCm/composable_kernel/pull/3396) | merged | available | Fix compilation errors with latest clang22 version. |
| [pull_request #3405](https://github.com/ROCm/composable_kernel/pull/3405) | merged | available | [CK Grouped Gemm] Disable split-k kernel for split-k > 1 with non-contiguous strides |
| [pull_request #3408](https://github.com/ROCm/composable_kernel/pull/3408) | merged | available | build: Hot fix to reduce massive build time by just disabling the ins… |
| [pull_request #3409](https://github.com/ROCm/composable_kernel/pull/3409) | merged | available | fix some minor error for test |
| [pull_request #3412](https://github.com/ROCm/composable_kernel/pull/3412) | merged | available | [CK Grouped Gemm] Fix workspace stride in two stage kernel |
| [pull_request #3413](https://github.com/ROCm/composable_kernel/pull/3413) | merged | available | Fix compilation multi target |
| [pull_request #3423](https://github.com/ROCm/composable_kernel/pull/3423) | merged | available | Fix FMHA fp8 hdim=64 incorrect result in MI200 |
| [pull_request #3438](https://github.com/ROCm/composable_kernel/pull/3438) | merged | available | Fix minor issues in cmake-ck-dev script |
| [pull_request #3466](https://github.com/ROCm/composable_kernel/pull/3466) | merged | available | [CK grouped gemm] Fix grouped gemm two stage HasMainK0BlockLoop |
| [pull_request #3477](https://github.com/ROCm/composable_kernel/pull/3477) | merged | available | fix: Compile error with ROCm6 |
| [pull_request #3478](https://github.com/ROCm/composable_kernel/pull/3478) | merged | available | Fix jenkinsfile for large tensor conv test |
| [pull_request #3479](https://github.com/ROCm/composable_kernel/pull/3479) | merged | available | Fix grouped conv fwd wmma porting |
| [pull_request #3487](https://github.com/ROCm/composable_kernel/pull/3487) | merged | available | Fix compilation with mainline compiler. |
| [pull_request #3489](https://github.com/ROCm/composable_kernel/pull/3489) | merged | available | [CK_TILE] MX FLATMM Fix M Padding |
| [pull_request #3491](https://github.com/ROCm/composable_kernel/pull/3491) | merged | available | Shuffle fix for gfx950 |
| [pull_request #3494](https://github.com/ROCm/composable_kernel/pull/3494) | merged | available | Fix grouped conv wrw kernels names |
| [pull_request #3496](https://github.com/ROCm/composable_kernel/pull/3496) | merged | available | Add support to gfx1153 and fix gfx115X WMMA config |
| [pull_request #3504](https://github.com/ROCm/composable_kernel/pull/3504) | closed | available | [CK_TILE][FMHA] Fix uninitialized sink_size in mask_info::decode() and filter redundant no-mask+sink instances |
| [pull_request #3513](https://github.com/ROCm/composable_kernel/pull/3513) | merged | available | Fix large tensor grouped conv bwd data test |
| [pull_request #3516](https://github.com/ROCm/composable_kernel/pull/3516) | merged | available | [CK_BUILDER] Fix compiler error from extra comma |
| [pull_request #3527](https://github.com/ROCm/composable_kernel/pull/3527) | merged | available | [CK TILE] Fix grouped conv kernels splitk and double lds |
| [pull_request #3531](https://github.com/ROCm/composable_kernel/pull/3531) | merged | available | fix mxfp8-gemm example failure |
| [pull_request #3541](https://github.com/ROCm/composable_kernel/pull/3541) | merged | available | Fix error when building with -DCMAKE_BUILD_TYPE=Debug |
| [pull_request #3554](https://github.com/ROCm/composable_kernel/pull/3554) | merged | available | [CK TILE ENGINE] CI fix for Basic Tile Engine |
| [pull_request #3555](https://github.com/ROCm/composable_kernel/pull/3555) | merged | available | [CK_TILE ENGINE] Fix incorrect List import in reduce_parameter.py |
| [pull_request #3557](https://github.com/ROCm/composable_kernel/pull/3557) | merged | available | CK Tile: fix some issues |
| [pull_request #3562](https://github.com/ROCm/composable_kernel/pull/3562) | merged | available | Fix grouped conv bwd data wmma check |
| [pull_request #3564](https://github.com/ROCm/composable_kernel/pull/3564) | merged | available | Batched gemm softmax gemm descriptor fix |
| [pull_request #3565](https://github.com/ROCm/composable_kernel/pull/3565) | closed | available | Fix GridwiseGemmDlMultipleD element op for FloatAcc!=FloatC |
| [pull_request #3569](https://github.com/ROCm/composable_kernel/pull/3569) | merged | available | [CK][Examples] Fixing stride issues in ck examples 68/69 by workaroun… |
| [pull_request #3579](https://github.com/ROCm/composable_kernel/pull/3579) | closed | available | Fix HIP target attributes on deduction guides as they're deprecated |
| [pull_request #3583](https://github.com/ROCm/composable_kernel/pull/3583) | merged | available | Fixing GEMM Multi D on Tile Engine |
| [pull_request #3593](https://github.com/ROCm/composable_kernel/pull/3593) | closed | available | [gfx906] Collection of fixes for MI50/MI60 (non-MFMA) GPUs |
| [pull_request #3611](https://github.com/ROCm/composable_kernel/pull/3611) | merged | available | [CK TILE] Fix basic gemm pipelines add v1 interwave pipeline |
| [pull_request #3615](https://github.com/ROCm/composable_kernel/pull/3615) | merged | available | [CK_TILE] Fix Int32 Overflow in Deterministic FMHA BWD |
| [pull_request #3622](https://github.com/ROCm/composable_kernel/pull/3622) | merged | available | Fixing Perfetto Image Notification |
| [pull_request #3624](https://github.com/ROCm/composable_kernel/pull/3624) | merged | available | [CK TILE] Enable CK TILE Conv Fwd tests in CI and fix check_err |
| [pull_request #3625](https://github.com/ROCm/composable_kernel/pull/3625) | merged | available | [CK_TILE] Fix alignment in Stream-K workspace buffer |
| [pull_request #3634](https://github.com/ROCm/composable_kernel/pull/3634) | merged | available | Solve the staging compiler regression and enhance the docker container execution in script/tools |
| [pull_request #3646](https://github.com/ROCm/composable_kernel/pull/3646) | closed | available | [CK_TILE] Fix LDS bank conflicts in CShuffleEpilogue with XOR swizzle |
| [pull_request #3658](https://github.com/ROCm/composable_kernel/pull/3658) | merged | available | fix some syntax errors |
| [pull_request #3666](https://github.com/ROCm/composable_kernel/pull/3666) | merged | available | Fix block scale init value |
| [pull_request #3672](https://github.com/ROCm/composable_kernel/pull/3672) | merged | available | [CK_TILE] Fix incompatible vector type arguments for the intrinsic calls |
| [pull_request #3674](https://github.com/ROCm/composable_kernel/pull/3674) | merged | available | Test fix for gemm_b_scale_xdl_v3. |
| [pull_request #3677](https://github.com/ROCm/composable_kernel/pull/3677) | merged | available | [CK_BUILDER] fix test related to changed xdl bwd cshuf v3 interface |
| [pull_request #3678](https://github.com/ROCm/composable_kernel/pull/3678) | closed | available | [CK_BUILDER] Fix missing template arguments in ConvBwdWeightV3 test |
| [pull_request #3681](https://github.com/ROCm/composable_kernel/pull/3681) | merged | available | Fix redundant cast in model sensitive rmsnorm |
| [pull_request #3683](https://github.com/ROCm/composable_kernel/pull/3683) | merged | available | Fix softmax unit test |
| [pull_request #3690](https://github.com/ROCm/composable_kernel/pull/3690) | closed | available | Revert "Fix redundant cast in model sensitive rmsnorm (#3681)" |
| [pull_request #3695](https://github.com/ROCm/composable_kernel/pull/3695) | closed | available | [CK TILE] fix numerical errors of preshuffle_b |
| [pull_request #3699](https://github.com/ROCm/composable_kernel/pull/3699) | merged | available | Fix path to ck tile conv fwd instance generator |
| [pull_request #3703](https://github.com/ROCm/composable_kernel/pull/3703) | merged | available | Fix one more lifetimebound error. |
| [issue #3712](https://github.com/ROCm/composable_kernel/issues/3712) | closed | discussion | [Issue]: [Critical/Correctness] Unsafe Assumptions on PageSize, LDS Layout, and Async Synchronization in FMHA Pipeline |
| [pull_request #3715](https://github.com/ROCm/composable_kernel/pull/3715) | closed | available | Fix uninitialized variable in float_to_bf16_rtn_asm() causing incorrect rounding under -O3 |
| [pull_request #3716](https://github.com/ROCm/composable_kernel/pull/3716) | closed | available | fix f8 moe splitk oob |
| [issue #3722](https://github.com/ROCm/composable_kernel/issues/3722) | closed | discussion | [Bug] int32 overflow in element_space_size causes silent zero outputs for large tensors (> 8.4M pages) |
| [issue #3724](https://github.com/ROCm/composable_kernel/issues/3724) | closed | discussion | [Bug]: CK WMMA kernels fail on gfx1150 — amd_wmma.hpp missing from gfx115x enablement |
| [pull_request #3726](https://github.com/ROCm/composable_kernel/pull/3726) | closed | available | Fix out of bounds modifications caused by negative topk_ids in MoeSortingMultiPhaseKernel_P0_v1 |
| [pull_request #3730](https://github.com/ROCm/composable_kernel/pull/3730) | closed | available | [CK][CK_TILE] Fix FMHA codegen group mode dispatcher for fwd & bwd  |
| [pull_request #3732](https://github.com/ROCm/composable_kernel/pull/3732) | closed | available | [ck_tile/fmha] Fix sink un-mask under right-window and emit fp8bf16 batch_prefill sink kernels |
| [pull_request #3733](https://github.com/ROCm/composable_kernel/pull/3733) | closed | available | [CK_TILE] fix(fmha): clamp paged KV lookups in batch prefill |
| [pull_request #3734](https://github.com/ROCm/composable_kernel/pull/3734) | closed | available | Fix/toy example gemm build errors |
| [pull_request #3742](https://github.com/ROCm/composable_kernel/pull/3742) | closed | available |  Fix static_assert in streamk_gemm_kernel.hpp |
| [pull_request #3747](https://github.com/ROCm/composable_kernel/pull/3747) | open | file_patches_available | [ck_tile][fmha] Gate unpadded qr_async_trload fwd instances on seqlen alignment |
| [issue #3753](https://github.com/ROCm/composable_kernel/issues/3753) | open | discussion | ck_tile 2:4-sparse SWMMAC (MmaOpFamily::SPARSE) produces incorrect results on gfx1201/RDNA4 — 3 bugs in compress_a_impl / iu4 path |
| [pull_request #3759](https://github.com/ROCm/composable_kernel/pull/3759) | open | available | ck_tile: fix 2:4-sparse SWMMAC correctness on gfx1201/RDNA4 (3 bugs) + fail→pass repro |
| [issue #3763](https://github.com/ROCm/composable_kernel/issues/3763) | open | discussion | [ck_tile] FastGeluAsm::operator()<float, float> returns wrong results from -O1 up: inline-asm scratch operand lacks earlyclobber |
| [pull_request #3764](https://github.com/ROCm/composable_kernel/pull/3764) | open | available | Fix codegen writing config.h into source tree |
| [pull_request #3765](https://github.com/ROCm/composable_kernel/pull/3765) | closed | available | fix(ck_tile): PermuteN epilogue applies wrong per-token/per-channel scales |
| [issue #3767](https://github.com/ROCm/composable_kernel/issues/3767) | open | discussion | [CK Tile] eight-waves ABQuant pipeline is incorrect at BQuantGroupSize::kN < 4, and its BPreshuffleQuant path has no loader |
| [pull_request #3768](https://github.com/ROCm/composable_kernel/pull/3768) | closed | available | fix(ck_tile): report the D-tensor layout rejection instead of failing silently |
| [pull_request #3769](https://github.com/ROCm/composable_kernel/pull/3769) | closed | available | fix(ck_tile): RowColQuant example allocates a 1x1 BQ tensor but reads N scales |
| [issue #3771](https://github.com/ROCm/composable_kernel/issues/3771) | open | discussion | [CK Tile] 8-wave ABQuant silently returns wrong results when BQuantGroupSize::kN < WarpGemm::kN |
| [pull_request #3775](https://github.com/ROCm/composable_kernel/pull/3775) | open | available | Fix large-M grouped GEMM addressing |
| [pull_request #3778](https://github.com/ROCm/composable_kernel/pull/3778) | merged | available | Fold scale_s into the exp2 exponent in the HSTU softmax fwd pipelines |
| [pull_request #3790](https://github.com/ROCm/composable_kernel/pull/3790) | closed | available | Fix gfx1250 WMMA exec interface for wavewise MMA |
| [issue #3794](https://github.com/ROCm/composable_kernel/issues/3794) | open | discussion | Tracking issue for #3792: relu2 CK XDL 2-stage MoE GEMM fix stalled on review |
