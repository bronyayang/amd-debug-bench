# ROCm/aiter: unpruned collection

All rows are retained for later review. Collection is not technical validation.

| Record | State | Evidence | Title |
|---|---|---|---|
| [pull_request #6](https://github.com/ROCm/aiter/pull/6) | merged | available | fix naive attn api args |
| [pull_request #8](https://github.com/ROCm/aiter/pull/8) | merged | available | fix err |
| [pull_request #16](https://github.com/ROCm/aiter/pull/16) | merged | available | edit ater/tuned_gemm.py bug |
| [pull_request #17](https://github.com/ROCm/aiter/pull/17) | merged | available | add tune instance, fix tuned_gemm bug |
| [pull_request #18](https://github.com/ROCm/aiter/pull/18) | merged | available | fix attention interface and others |
| [pull_request #46](https://github.com/ROCm/aiter/pull/46) | merged | available | fa_a8w16 fix |
| [pull_request #64](https://github.com/ROCm/aiter/pull/64) | merged | available | fix quant test fail |
| [pull_request #67](https://github.com/ROCm/aiter/pull/67) | merged | available | Fix ck fmoe |
| [issue #74](https://github.com/ROCm/aiter/issues/74) | closed | discussion | [Issue] Please fix OSRB identified issue: unapproved product names |
| [issue #76](https://github.com/ROCm/aiter/issues/76) | closed | discussion | [Issue] Please fix OSRB identified issue: Please run SAST scan |
| [pull_request #104](https://github.com/ROCm/aiter/pull/104) | merged | available | fix asm_layout |
| [pull_request #131](https://github.com/ROCm/aiter/pull/131) | merged | available | fix |
| [pull_request #132](https://github.com/ROCm/aiter/pull/132) | merged | available | fix native pa for gqa |
| [pull_request #150](https://github.com/ROCm/aiter/pull/150) | merged | available | fix logic of AITER_ENABLE_VSKIP |
| [pull_request #157](https://github.com/ROCm/aiter/pull/157) | merged | available | fix ckmoe interface |
| [pull_request #180](https://github.com/ROCm/aiter/pull/180) | merged | available | fix the return type of CK MoE |
| [pull_request #183](https://github.com/ROCm/aiter/pull/183) | merged | available | fix |
| [pull_request #196](https://github.com/ROCm/aiter/pull/196) | merged | available | update ck & some fix |
| [issue #211](https://github.com/ROCm/aiter/issues/211) | closed | discussion | [Feature] Add rotating_buffer and icache_flush to improve test and tuning accuracy |
| [issue #212](https://github.com/ROCm/aiter/issues/212) | closed | discussion | [Issue]: test_moe_2stage produces wrong results |
| [pull_request #227](https://github.com/ROCm/aiter/pull/227) | merged | available | Fix bug of incorrect incorrect dout shape |
| [pull_request #230](https://github.com/ROCm/aiter/pull/230) | merged | available | Fix Illegal Memroy Access and Unfair Compare Test Code |
| [pull_request #252](https://github.com/ROCm/aiter/pull/252) | merged | available | fix moe sorting issue for very large token number |
| [issue #257](https://github.com/ROCm/aiter/issues/257) | closed | discussion | [Issue]: moe_ck2stages Mixtral TP8 fails |
| [pull_request #268](https://github.com/ROCm/aiter/pull/268) | merged | available | fix fmha varlen compile error |
| [pull_request #284](https://github.com/ROCm/aiter/pull/284) | merged | patch not collected | xcd remapping utils and fixed accuracy issue when group_size_m = 8 persistent MoE |
| [pull_request #288](https://github.com/ROCm/aiter/pull/288) | merged | available | [fix]: elementwise broadcast (m, 1, k) error |
| [issue #289](https://github.com/ROCm/aiter/issues/289) | open | discussion | test_mha.py:test_mha_backward fails with causal=True and seqlen_q < seqlen_k |
| [issue #291](https://github.com/ROCm/aiter/issues/291) | closed | discussion | [Issue]: Accuracy issue of AITER MoE Tkw1 kernel |
| [pull_request #300](https://github.com/ROCm/aiter/pull/300) | merged | available | Fix random file not found error |
| [pull_request #310](https://github.com/ROCm/aiter/pull/310) | merged | available | fix block table bugs |
| [pull_request #334](https://github.com/ROCm/aiter/pull/334) | merged | available | fix oom and other bugs |
| [pull_request #343](https://github.com/ROCm/aiter/pull/343) | merged | available | [TRITON]: Fix Triton Benchmarks Import Paths |
| [pull_request #345](https://github.com/ROCm/aiter/pull/345) | closed | available | fix moe ci test |
| [pull_request #359](https://github.com/ROCm/aiter/pull/359) | merged | available | Minor fixes to a8w8 blockscale GEMM input generation |
| [pull_request #366](https://github.com/ROCm/aiter/pull/366) | merged | unavailable | Remove restriction on M/N/K alignment for gemm a8w8 blockscale |
| [pull_request #397](https://github.com/ROCm/aiter/pull/397) | merged | unavailable | AITER Ruff Fixes |
| [pull_request #398](https://github.com/ROCm/aiter/pull/398) | merged | available | Triton Unit Test RoPE MoE fixes |
| [pull_request #399](https://github.com/ROCm/aiter/pull/399) | closed | available | [TRITON]: Ruff Fixes |
| [pull_request #400](https://github.com/ROCm/aiter/pull/400) | closed | unavailable | [TRITON] MHA Int64 Stride |
| [pull_request #409](https://github.com/ROCm/aiter/pull/409) | merged | available | Fix c++ api use case |
| [pull_request #411](https://github.com/ROCm/aiter/pull/411) | merged | available | [TRITON]: Fix MLA Decode comparison |
| [pull_request #425](https://github.com/ROCm/aiter/pull/425) | merged | available | Sync CK batch_prefill codegen error fix |
| [pull_request #434](https://github.com/ROCm/aiter/pull/434) | merged | available | [Triton] int64 strides |
| [pull_request #438](https://github.com/ROCm/aiter/pull/438) | merged | available | fix c10::optinoal |
| [pull_request #440](https://github.com/ROCm/aiter/pull/440) | merged | available | [Triton] Fix gemm mxfp4 for memory access error due to parsing faulty EVEN_K |
| [pull_request #443](https://github.com/ROCm/aiter/pull/443) | merged | available | Fix vllm benchmark ci |
| [pull_request #444](https://github.com/ROCm/aiter/pull/444) | merged | available | Fix git version info in clang version string |
| [pull_request #448](https://github.com/ROCm/aiter/pull/448) | merged | available | [Fix] aiter installed/usable with gfx950 |
| [pull_request #449](https://github.com/ROCm/aiter/pull/449) | merged | available | fix PREBUILD_KERNELS=1 build deps |
| [pull_request #451](https://github.com/ROCm/aiter/pull/451) | merged | available | fix typo in build script |
| [pull_request #463](https://github.com/ROCm/aiter/pull/463) | merged | available | fix: add missing column `cu_num` for `gemm_a8w8_blockscale_tune.py` |
| [pull_request #467](https://github.com/ROCm/aiter/pull/467) | merged | available | [TRITON]: Cast offs to int64 to prevent overflow for large GEMM shapes |
| [pull_request #469](https://github.com/ROCm/aiter/pull/469) | closed | available | Enable torch compile and fix torch API |
| [pull_request #481](https://github.com/ROCm/aiter/pull/481) | closed | available | [WIP]: Fix FA fwd group mode hd192 invalid args |
| [pull_request #483](https://github.com/ROCm/aiter/pull/483) | merged | available | Fix FA group mode hd192 runtime error |
| [pull_request #489](https://github.com/ROCm/aiter/pull/489) | merged | available | fix corner case |
| [pull_request #490](https://github.com/ROCm/aiter/pull/490) | merged | available | Fix tests and benchmarking for preshuffled fp4 |
| [pull_request #498](https://github.com/ROCm/aiter/pull/498) | merged | available | Fix rtp mla cpp mtp |
| [pull_request #520](https://github.com/ROCm/aiter/pull/520) | closed | available | Fixes on typename and ambiguous func |
| [pull_request #522](https://github.com/ROCm/aiter/pull/522) | merged | available | [fix]: replace static_cast<float>(half) |
| [pull_request #526](https://github.com/ROCm/aiter/pull/526) | merged | available | moe_ep_fix_test_g1u0 |
| [pull_request #535](https://github.com/ROCm/aiter/pull/535) | closed | available | [fix]: binary kernels compile slowly |
| [pull_request #540](https://github.com/ROCm/aiter/pull/540) | closed | available | [fix]: binary_operator compiles slowly |
| [pull_request #541](https://github.com/ROCm/aiter/pull/541) | merged | available | [fix]: binary_operator codegen |
| [pull_request #550](https://github.com/ROCm/aiter/pull/550) | closed | available | [TRITON]: Fix strides for MHA bkwd |
| [pull_request #551](https://github.com/ROCm/aiter/pull/551) | merged | available | [TRITON]: Disable MHA Strides Unit Test |
| [pull_request #556](https://github.com/ROCm/aiter/pull/556) | merged | available | [TRITON]: Add strides support to new MHA bkwd kernels |
| [pull_request #557](https://github.com/ROCm/aiter/pull/557) | merged | available | Fix torch-compile error |
| [pull_request #568](https://github.com/ROCm/aiter/pull/568) | merged | available | Fix format error in .clang-format |
| [pull_request #575](https://github.com/ROCm/aiter/pull/575) | closed | available | fix moe ep per token out zero issues |
| [pull_request #582](https://github.com/ROCm/aiter/pull/582) | closed | available | Fix rmsnorm & layernorm strides |
| [pull_request #589](https://github.com/ROCm/aiter/pull/589) | closed | available | fix moe weight out of range when large expert num |
| [pull_request #592](https://github.com/ROCm/aiter/pull/592) | merged | available | fix prebuild |
| [pull_request #599](https://github.com/ROCm/aiter/pull/599) | merged | available | Fix compile error in MI350 with ROCm7 |
| [pull_request #604](https://github.com/ROCm/aiter/pull/604) | merged | available | [TRITON]: Fix num_warps typo which was causing performance issues |
| [pull_request #608](https://github.com/ROCm/aiter/pull/608) | merged | available | Fix prebuild 350 |
| [pull_request #609](https://github.com/ROCm/aiter/pull/609) | merged | available | [fix]: elementwise prebuild slow |
| [pull_request #611](https://github.com/ROCm/aiter/pull/611) | merged | available | [fix]: change ar namespace |
| [pull_request #612](https://github.com/ROCm/aiter/pull/612) | merged | available | fix NUM_Q_HEADS - 1 in remap_xcd in _attn_fwd |
| [pull_request #618](https://github.com/ROCm/aiter/pull/618) | merged | available | [TRITON]: pid grid fix |
| [pull_request #627](https://github.com/ROCm/aiter/pull/627) | merged | available | Fix Precision Issue in RoPE Tests |
| [pull_request #630](https://github.com/ROCm/aiter/pull/630) | closed | available | Fix Triton compilation error in remap_xcd function |
| [pull_request #634](https://github.com/ROCm/aiter/pull/634) | merged | available | [TRITON]: use int64 strides by default for MHA |
| [pull_request #636](https://github.com/ROCm/aiter/pull/636) | merged | available | Fix error message for rocminfo |
| [pull_request #639](https://github.com/ROCm/aiter/pull/639) | merged | available | Fix test_pa_ragged.py use_alibi=True test cases |
| [pull_request #640](https://github.com/ROCm/aiter/pull/640) | merged | available | fix for fp8 e4m3fn |
| [pull_request #644](https://github.com/ROCm/aiter/pull/644) | closed | available | Pa fix |
| [pull_request #646](https://github.com/ROCm/aiter/pull/646) | merged | available | Fix FA fwd nan issue |
| [pull_request #653](https://github.com/ROCm/aiter/pull/653) | merged | available | Fix ck_gemm_a4w4_blockscale tune with splitK |
| [pull_request #674](https://github.com/ROCm/aiter/pull/674) | closed | available | [fix]: ar small case optimize |
| [pull_request #681](https://github.com/ROCm/aiter/pull/681) | merged | available | fix gemm a4w4 compile issue |
| [pull_request #682](https://github.com/ROCm/aiter/pull/682) | merged | available | Gemm a8w8 bpreshuffle api fix |
| [pull_request #684](https://github.com/ROCm/aiter/pull/684) | merged | available | fix fmoe  a8w8 ck stage2 not support inter_dim % 256 = 0 |
| [pull_request #692](https://github.com/ROCm/aiter/pull/692) | merged | available | fix prebuild file path |
| [pull_request #705](https://github.com/ROCm/aiter/pull/705) | merged | available | [TRITON]: extend attention bf16 text fix |
| [pull_request #707](https://github.com/ROCm/aiter/pull/707) | merged | available | Fix swa condition in FA bwd v3 api |
| [pull_request #708](https://github.com/ROCm/aiter/pull/708) | merged | available | fix topk bug |
| [pull_request #717](https://github.com/ROCm/aiter/pull/717) | merged | available | fix bug in splitK select |
| [pull_request #733](https://github.com/ROCm/aiter/pull/733) | merged | available | fix multiprocess tuning problem |
| [pull_request #734](https://github.com/ROCm/aiter/pull/734) | merged | available | Fix fmha codegen when pip install aiter |
| [pull_request #748](https://github.com/ROCm/aiter/pull/748) | merged | available | [TRITON] mha benchmark fix |
| [pull_request #749](https://github.com/ROCm/aiter/pull/749) | closed | available | Fix scale preshuffling  |
| [pull_request #751](https://github.com/ROCm/aiter/pull/751) | merged | available | fix random precision issues:192/224x256 tile asm so files |
| [pull_request #756](https://github.com/ROCm/aiter/pull/756) | closed | available | Fix issues in sglang ci test |
| [pull_request #758](https://github.com/ROCm/aiter/pull/758) | merged | available | fix quant_type=1x128(128x128) can't use tuned_fmoe cfg |
| [pull_request #761](https://github.com/ROCm/aiter/pull/761) | merged | available | fix confilct between AITER_REBUILD and gen_func |
| [pull_request #766](https://github.com/ROCm/aiter/pull/766) | closed | available | fix missing-braces warning |
| [pull_request #769](https://github.com/ROCm/aiter/pull/769) | merged | available | Fix issues in sglang ci test when it's from a forked repo. |
| [pull_request #770](https://github.com/ROCm/aiter/pull/770) | merged | available | fix missing-braces warning during compilation |
| [pull_request #772](https://github.com/ROCm/aiter/pull/772) | merged | available | fix arg parser in pa_v1.py main entry |
| [pull_request #775](https://github.com/ROCm/aiter/pull/775) | closed | available | [fix]: ar interface mismatch |
| [pull_request #781](https://github.com/ROCm/aiter/pull/781) | closed | available | Fix issues in sglang test |
| [pull_request #782](https://github.com/ROCm/aiter/pull/782) | merged | available | Fix FA fwd asm limitation |
| [pull_request #783](https://github.com/ROCm/aiter/pull/783) | merged | available | Make Gemm and other ops return Tesnor And graph break fix |
| [pull_request #787](https://github.com/ROCm/aiter/pull/787) | merged | available | Fix MHA build failed |
| [pull_request #794](https://github.com/ROCm/aiter/pull/794) | merged | available | fix test_rmsnorm2dFusedAddQuant.py --mode 3 |
| [pull_request #796](https://github.com/ROCm/aiter/pull/796) | merged | available | fix typehint for rmsnorm2d_fwd_with_add_smoothquant |
| [pull_request #797](https://github.com/ROCm/aiter/pull/797) | merged | available | Fix get_num, gfx, get_padded_m and other breaks in dynamo |
| [pull_request #799](https://github.com/ROCm/aiter/pull/799) | merged | available | fix ep test |
| [pull_request #800](https://github.com/ROCm/aiter/pull/800) | merged | available | Fix issues in sglang test |
| [pull_request #802](https://github.com/ROCm/aiter/pull/802) | merged | available | fix time calculate when multiple same kernels in one test |
| [pull_request #807](https://github.com/ROCm/aiter/pull/807) | merged | available | [fix]: fix ar 1stage sync error |
| [pull_request #809](https://github.com/ROCm/aiter/pull/809) | closed | available | [fix]: allreduce precision error |
| [pull_request #810](https://github.com/ROCm/aiter/pull/810) | merged | available | update CK to fix fa fwd build error |
| [pull_request #813](https://github.com/ROCm/aiter/pull/813) | merged | available | Fix issues in Triton Test |
| [pull_request #820](https://github.com/ROCm/aiter/pull/820) | merged | available | Fix mha running without bwd and torch 2.9 in compatible |
| [pull_request #823](https://github.com/ROCm/aiter/pull/823) | merged | available | [fix]: custom_allreduce precision bug |
| [pull_request #827](https://github.com/ROCm/aiter/pull/827) | merged | available | Fix torch2.4 not support infer_schema with str having default value |
| [pull_request #828](https://github.com/ROCm/aiter/pull/828) | merged | available | [fix]: replace 512 as smem_gpu_loop_stride |
| [pull_request #829](https://github.com/ROCm/aiter/pull/829) | merged | available | [fix]: replace 512 as smem_gpu_loop_stride |
| [pull_request #830](https://github.com/ROCm/aiter/pull/830) | merged | available | Fix prebuild collapse |
| [pull_request #833](https://github.com/ROCm/aiter/pull/833) | closed | available | Fix output scaling |
| [pull_request #843](https://github.com/ROCm/aiter/pull/843) | closed | available | fix get_gfx_list import error |
| [pull_request #845](https://github.com/ROCm/aiter/pull/845) | merged | available | Fix FA codegen import path |
| [pull_request #846](https://github.com/ROCm/aiter/pull/846) | merged | available | Disable getHipblasltKernelName to fix tune error |
| [pull_request #849](https://github.com/ROCm/aiter/pull/849) | merged | available | fix gfx950 |
| [pull_request #854](https://github.com/ROCm/aiter/pull/854) | merged | available | Update  ck_tile::make_kernel interface to fix the build |
| [pull_request #857](https://github.com/ROCm/aiter/pull/857) | merged | available | Fix old torch version not support ignore_method |
| [pull_request #860](https://github.com/ROCm/aiter/pull/860) | merged | available | Fix mha gen_fake impl error and rope acc issue in torch.compile |
| [pull_request #861](https://github.com/ROCm/aiter/pull/861) | merged | available | fix fp4 gemm precision issue |
| [issue #862](https://github.com/ROCm/aiter/issues/862) | open | discussion | [feat]: fix splitK ASM kernel wrong output when splitK=0 |
| [pull_request #863](https://github.com/ROCm/aiter/pull/863) | merged | available | fix fmoe autotune and tuned_gemm |
| [pull_request #865](https://github.com/ROCm/aiter/pull/865) | merged | available | fix typo |
| [pull_request #874](https://github.com/ROCm/aiter/pull/874) | merged | available | Update CK to Fix Build Error for Instances with ELEMENTWISE_BIAS |
| [pull_request #876](https://github.com/ROCm/aiter/pull/876) | merged | available | fix init_dist_env world_size==1 use car and  comment out get_distribu… |
| [pull_request #877](https://github.com/ROCm/aiter/pull/877) | merged | available | fix splitk kernel precision issues |
| [pull_request #883](https://github.com/ROCm/aiter/pull/883) | merged | available | moe_op fix typo |
| [pull_request #890](https://github.com/ROCm/aiter/pull/890) | merged | available | [Triton] Constexpr function bug fix |
| [pull_request #892](https://github.com/ROCm/aiter/pull/892) | closed | available | Update test_dispatch_combine.py fix run_mori  |
| [pull_request #893](https://github.com/ROCm/aiter/pull/893) | merged | available | 085 aiter mla fix fill |
| [pull_request #903](https://github.com/ROCm/aiter/pull/903) | merged | available | Fix FA cpp api build error |
| [pull_request #916](https://github.com/ROCm/aiter/pull/916) | merged | available | GPT OSS bug fixes |
| [pull_request #919](https://github.com/ROCm/aiter/pull/919) | closed | available | fix fp4 gemm precision issue (#861) |
| [pull_request #921](https://github.com/ROCm/aiter/pull/921) | merged | available | [fix]: ci oom err |
| [pull_request #924](https://github.com/ROCm/aiter/pull/924) | merged | available | grouped topk bug fixed |
| [pull_request #925](https://github.com/ROCm/aiter/pull/925) | merged | available | Fix mtp |
| [pull_request #931](https://github.com/ROCm/aiter/pull/931) | merged | available | fix moe tuner |
| [pull_request #935](https://github.com/ROCm/aiter/pull/935) | merged | available | fix wrong profiling time when tuning with splitk enabled |
| [issue #940](https://github.com/ROCm/aiter/issues/940) | open | discussion | [Issue]: possible wrong vector width for fp8/int8 and fp16/bf16 |
| [pull_request #941](https://github.com/ROCm/aiter/pull/941) | merged | available | fix mla lds resources |
| [pull_request #945](https://github.com/ROCm/aiter/pull/945) | closed | available | fix_user_install |
| [pull_request #948](https://github.com/ROCm/aiter/pull/948) | merged | available | [TRITON]: Disable shape for a8w8(Failing due to compiler bug) |
| [pull_request #950](https://github.com/ROCm/aiter/pull/950) | merged | available | Fix torch 2.7 not aware contiguous in torch.compile |
| [pull_request #951](https://github.com/ROCm/aiter/pull/951) | merged | available | fix the fwd_v3 condition,when batch mode, a.seqlen_q == a.seqlen_k, mask type can be mask_top_left |
| [pull_request #960](https://github.com/ROCm/aiter/pull/960) | merged | available | Fix torch contiguous issue |
| [pull_request #961](https://github.com/ROCm/aiter/pull/961) | merged | available | Fix rmsnorm2dFusedAddQuant error since custom op SymInt issue |
| [pull_request #962](https://github.com/ROCm/aiter/pull/962) | merged | available | [fix]: access dangling ptr in ar interface |
| [issue #964](https://github.com/ROCm/aiter/issues/964) | open | discussion | [Issue]:mi350 f4gemm kernel 256x256 corner case hang |
| [pull_request #967](https://github.com/ROCm/aiter/pull/967) | merged | available | Fix get_hip_quant graph breaks |
| [pull_request #969](https://github.com/ROCm/aiter/pull/969) | merged | available | Fix rms norm int error |
| [pull_request #970](https://github.com/ROCm/aiter/pull/970) | merged | available | fix asm_mha_varlen_fwd.cu the output stride error |
| [pull_request #972](https://github.com/ROCm/aiter/pull/972) | merged | available | fix asm splitk tune in gemm_a4w4_blockscale |
| [issue #974](https://github.com/ROCm/aiter/issues/974) | closed | discussion | [Issue]: Incorrect MXFP4 mantissa rounding |
| [pull_request #975](https://github.com/ROCm/aiter/pull/975) | merged | available | [TRITON] fix: MXFP4 mantissa rounding |
| [pull_request #979](https://github.com/ROCm/aiter/pull/979) | closed | available | fix the fwd_v3 condition error, when batch mode and seqlen_q is equal to seqlen_k, mask type can be mask_top_left |
| [issue #980](https://github.com/ROCm/aiter/issues/980) | closed | discussion | Fix multiprocessing PicklingError in setup.py during build |
| [pull_request #981](https://github.com/ROCm/aiter/pull/981) | closed | available | fix(setup): replace multiprocessing with sequential execution |
| [pull_request #991](https://github.com/ROCm/aiter/pull/991) | merged | available | Update core.py to fix typo |
| [pull_request #992](https://github.com/ROCm/aiter/pull/992) | merged | available | fix kwidth |
| [pull_request #994](https://github.com/ROCm/aiter/pull/994) | merged | available | fix the bshd-bhsd bhsd-bshd bs3hd error |
| [pull_request #1001](https://github.com/ROCm/aiter/pull/1001) | merged | available | Fix sglang acc issue by inplace all ops |
| [pull_request #1004](https://github.com/ROCm/aiter/pull/1004) | closed | available | Fix moe torch fp4x2 |
| [pull_request #1005](https://github.com/ROCm/aiter/pull/1005) | merged | available | Fix vllm server running error in rotary forward_hip and get_padded_m module fail in CI |
| [pull_request #1006](https://github.com/ROCm/aiter/pull/1006) | closed | available | Fix moe dtype fp4 |
| [pull_request #1007](https://github.com/ROCm/aiter/pull/1007) | merged | available | fix moe blockscale bug |
| [pull_request #1010](https://github.com/ROCm/aiter/pull/1010) | merged | available | Ninja build non-determinism fix |
| [pull_request #1017](https://github.com/ROCm/aiter/pull/1017) | merged | available | [fix] fix quickreduce condition and ci |
| [pull_request #1018](https://github.com/ROCm/aiter/pull/1018) | merged | available | fix moe stage2 when aot prebuild |
| [pull_request #1025](https://github.com/ROCm/aiter/pull/1025) | merged | available | Fix moe dtype fp4 new |
| [pull_request #1027](https://github.com/ROCm/aiter/pull/1027) | merged | available | fix(build): force platform-specific wheels |
| [pull_request #1028](https://github.com/ROCm/aiter/pull/1028) | closed | available | Fix rocm 7 for aiter |
| [pull_request #1031](https://github.com/ROCm/aiter/pull/1031) | closed | available | [TRITON] Fix GEMM a16w16 and a8w8 splitK Triton |
| [pull_request #1037](https://github.com/ROCm/aiter/pull/1037) | merged | available | Fix wrapper impl and make mha return tuple |
| [pull_request #1054](https://github.com/ROCm/aiter/pull/1054) | merged | available | Fix torch 2.4 not support mutates='unknown' |
| [pull_request #1056](https://github.com/ROCm/aiter/pull/1056) | merged | available | topk check nan for input |
| [pull_request #1057](https://github.com/ROCm/aiter/pull/1057) | merged | available | fix mla metadata&reduce perf |
| [pull_request #1077](https://github.com/ROCm/aiter/pull/1077) | merged | available | Jit core fix for a8w8 with bias |
| [pull_request #1079](https://github.com/ROCm/aiter/pull/1079) | merged | available | fix a8w8_blockscale_bpreshuffle tune result and add summary results |
| [issue #1080](https://github.com/ROCm/aiter/issues/1080) | closed | discussion | [Issue]: check_args() in aiter/jit/core.py causes crashes |
| [pull_request #1083](https://github.com/ROCm/aiter/pull/1083) | merged | available | 085 fix topk |
| [pull_request #1085](https://github.com/ROCm/aiter/pull/1085) | closed | available | fix the issue of writing all tuning results to excel and standardize … |
| [pull_request #1086](https://github.com/ROCm/aiter/pull/1086) | merged | available | fix moe_fused_gate meet nan data bug |
| [pull_request #1087](https://github.com/ROCm/aiter/pull/1087) | merged | available | 085 fix topk2 |
| [pull_request #1090](https://github.com/ROCm/aiter/pull/1090) | merged | available | minor fix --preshuffle, in  test_gemm_a8w8_blockscale |
| [pull_request #1093](https://github.com/ROCm/aiter/pull/1093) | merged | available | [MI35X] Fix known issues in aiter fa |
| [pull_request #1097](https://github.com/ROCm/aiter/pull/1097) | merged | available | Fix missing gradlib directory copy for PREBUILD_KERNELS=1 builds |
| [pull_request #1100](https://github.com/ROCm/aiter/pull/1100) | merged | available | Wrapper query_sol to fix dynamic error in tgemm |
| [pull_request #1105](https://github.com/ROCm/aiter/pull/1105) | merged | available | [MI35X] Fix FA cpp api compile error & remove batch stride in FA fwd varlen |
| [pull_request #1109](https://github.com/ROCm/aiter/pull/1109) | merged | available | fix benchmark_mha_fwd compile error |
| [pull_request #1110](https://github.com/ROCm/aiter/pull/1110) | merged | available | CI: Fix aiter test in main branch |
| [pull_request #1118](https://github.com/ROCm/aiter/pull/1118) | merged | available | CI: Fix sglang and vllm tests fork PR  |
| [pull_request #1133](https://github.com/ROCm/aiter/pull/1133) | closed | file_patches_available | Various benchmark script fixes |
| [pull_request #1139](https://github.com/ROCm/aiter/pull/1139) | merged | available | fix the error in the fwd v3 api when the group mode not supported swa yet |
| [pull_request #1142](https://github.com/ROCm/aiter/pull/1142) | merged | available | CI: Fix issues in vLLM benchmark |
| [pull_request #1144](https://github.com/ROCm/aiter/pull/1144) | merged | available | [MI35X] Fix FA bwd result mismatch when sq==1 |
| [pull_request #1145](https://github.com/ROCm/aiter/pull/1145) | merged | available | Fix sgl deepseek error with cudagraph plus torch.compile |
| [pull_request #1146](https://github.com/ROCm/aiter/pull/1146) | merged | available | fix the mha pytest err |
| [pull_request #1149](https://github.com/ROCm/aiter/pull/1149) | merged | available | Revert "CI: Fix issues in vLLM benchmark (#1142)" |
| [issue #1156](https://github.com/ROCm/aiter/issues/1156) | closed | discussion | [Issue]: ImportError: generic_type: type "QuantType" is already registered! |
| [issue #1158](https://github.com/ROCm/aiter/issues/1158) | closed | discussion | [Issue]: FP8/FP4 MoE with EP |
| [pull_request #1170](https://github.com/ROCm/aiter/pull/1170) | merged | available | [MI35X] Fix meta mha 950 error to make guard return bool func itself |
| [pull_request #1173](https://github.com/ROCm/aiter/pull/1173) | closed | available | fix pa fp8 on mi35x |
| [pull_request #1175](https://github.com/ROCm/aiter/pull/1175) | merged | available | Fix tune gemm breaks in Atom |
| [pull_request #1177](https://github.com/ROCm/aiter/pull/1177) | closed | available | fix torch compile when using fp8 fla |
| [pull_request #1189](https://github.com/ROCm/aiter/pull/1189) | merged | available | fix_prebuild |
| [pull_request #1191](https://github.com/ROCm/aiter/pull/1191) | merged | available | [bug] fix qr when variable input |
| [pull_request #1196](https://github.com/ROCm/aiter/pull/1196) | merged | available | Fix FA cpp api multi target build |
| [pull_request #1198](https://github.com/ROCm/aiter/pull/1198) | merged | available | fix test_concat_cache_mla |
| [pull_request #1206](https://github.com/ROCm/aiter/pull/1206) | merged | available | Revert "fix a8w8 kernel name" |
| [pull_request #1215](https://github.com/ROCm/aiter/pull/1215) | merged | available | fix moe |
| [pull_request #1219](https://github.com/ROCm/aiter/pull/1219) | merged | available | [TRITON] Fix fp8 bmm op unit test bug on MI350 |
| [pull_request #1221](https://github.com/ROCm/aiter/pull/1221) | merged | available | fix repeated unnecessary device check |
| [pull_request #1231](https://github.com/ROCm/aiter/pull/1231) | merged | available | fix mqa stride para overflow |
| [pull_request #1232](https://github.com/ROCm/aiter/pull/1232) | closed | available | [TRITON] FP8 blockscale fix and finetuning for Deepseek on MI300 series |
| [pull_request #1237](https://github.com/ROCm/aiter/pull/1237) | merged | available | fix the problem that v3's performance is worse than ck's |
| [pull_request #1242](https://github.com/ROCm/aiter/pull/1242) | merged | available | [Triton] [355_wip_triton] AOT fix |
| [pull_request #1246](https://github.com/ROCm/aiter/pull/1246) | closed | available | CI: Fix prebuild issues in sglang tests |
| [pull_request #1249](https://github.com/ROCm/aiter/pull/1249) | merged | available | Wrapper gemm to fix get_config lru cache break |
| [pull_request #1250](https://github.com/ROCm/aiter/pull/1250) | merged | available | [MI35x] fix gfx950 build error  |
| [pull_request #1255](https://github.com/ROCm/aiter/pull/1255) | merged | available | CI: Fix issues in Aiter release CI |
| [pull_request #1256](https://github.com/ROCm/aiter/pull/1256) | merged | available | Fix build bdist wheel error |
| [pull_request #1258](https://github.com/ROCm/aiter/pull/1258) | merged | available | Fix rowwise a8w8 gemm in swizzled hipb_mm |
| [pull_request #1261](https://github.com/ROCm/aiter/pull/1261) | merged | available | [TRITON] Instruction shape fix for Gluon gemm_a8w8_blockscale kernel |
| [pull_request #1268](https://github.com/ROCm/aiter/pull/1268) | merged | available | ca_refactor_fix |
| [pull_request #1271](https://github.com/ROCm/aiter/pull/1271) | merged | available | fix_fp4_quant_dtype |
| [pull_request #1276](https://github.com/ROCm/aiter/pull/1276) | merged | available | [MI35X] fix core check |
| [pull_request #1277](https://github.com/ROCm/aiter/pull/1277) | merged | available | fix the python mha test run_perftest error |
| [pull_request #1279](https://github.com/ROCm/aiter/pull/1279) | merged | available | fix aot |
| [pull_request #1280](https://github.com/ROCm/aiter/pull/1280) | closed | available | [torch 2.4]Fix unsupported default dtype for gemm_a8w8_blockscale op |
| [pull_request #1285](https://github.com/ROCm/aiter/pull/1285) | closed | available | PA Fix to avoid paged attention v2 |
| [pull_request #1294](https://github.com/ROCm/aiter/pull/1294) | closed | available | Temporary PR for Fixing a PA issue. Will Remove once the owner merged it. |
| [pull_request #1297](https://github.com/ROCm/aiter/pull/1297) | merged | available | Fix how to update accumulator for dot_scaled |
| [pull_request #1299](https://github.com/ROCm/aiter/pull/1299) | merged | available | Fix ATOM fp8 model quant fail issue in torch compile |
| [pull_request #1301](https://github.com/ROCm/aiter/pull/1301) | merged | available | feat - pa_fwd support block map with stride in num_kv_heads_dim |
| [pull_request #1305](https://github.com/ROCm/aiter/pull/1305) | merged | available | fix fwd perf calc error |
| [pull_request #1306](https://github.com/ROCm/aiter/pull/1306) | closed | available | Fix QuantType enum registration to support all pybind11/PyTorch version combinations |
| [pull_request #1307](https://github.com/ROCm/aiter/pull/1307) | merged | available | Fix the lint issue |
| [pull_request #1311](https://github.com/ROCm/aiter/pull/1311) | merged | available | Fix paged_mqa_logits mismatch when mtp > 1 |
| [pull_request #1313](https://github.com/ROCm/aiter/pull/1313) | merged | available | Fix gemm tuner error mi350 |
| [pull_request #1316](https://github.com/ROCm/aiter/pull/1316) | merged | available | Fix displaying supported architectures |
| [pull_request #1319](https://github.com/ROCm/aiter/pull/1319) | merged | available | 085 aiter fix mla |
| [pull_request #1322](https://github.com/ROCm/aiter/pull/1322) | merged | available | Fix global variable torch_fp8 initialization caused issue |
| [pull_request #1329](https://github.com/ROCm/aiter/pull/1329) | merged | available | fix_bf16gemm_asm |
| [pull_request #1333](https://github.com/ROCm/aiter/pull/1333) | merged | available | fix graph_breaks by return tensor for bool op |
| [pull_request #1334](https://github.com/ROCm/aiter/pull/1334) | merged | available | Fix pa_mqa_logits when running on triton<3.4 + JIT |
| [pull_request #1335](https://github.com/ROCm/aiter/pull/1335) | merged | available | [fix]: car 6 rank coredump |
| [pull_request #1342](https://github.com/ROCm/aiter/pull/1342) | merged | available | fix tune error caused by merge tuned_file |
| [pull_request #1348](https://github.com/ROCm/aiter/pull/1348) | merged | available | Wrapper_flash_attn_backward custom op to avoid functionalize fallback and fix guard logic |
| [pull_request #1352](https://github.com/ROCm/aiter/pull/1352) | merged | available | Fix issue in metadata v1.2 where batch size is too large |
| [pull_request #1361](https://github.com/ROCm/aiter/pull/1361) | merged | available | [Fix] update ck to fix fp4 gemm issue |
| [pull_request #1362](https://github.com/ROCm/aiter/pull/1362) | merged | available | [Fix] Add sliding window feature for paged_attention_v1 |
| [pull_request #1369](https://github.com/ROCm/aiter/pull/1369) | merged | available | Fix comment of triton kernel fused_rms_mxfp4_quant |
| [pull_request #1370](https://github.com/ROCm/aiter/pull/1370) | merged | available | bug fix |
| [pull_request #1376](https://github.com/ROCm/aiter/pull/1376) | merged | available | [fix]: add ar switch |
| [pull_request #1379](https://github.com/ROCm/aiter/pull/1379) | closed | available | [TRITON] Bug fix |
| [pull_request #1387](https://github.com/ROCm/aiter/pull/1387) | merged | available | Use torch.zeros_like instead of empty_like to prevent accuracy drop in CAR |
| [issue #1391](https://github.com/ROCm/aiter/issues/1391) | open | discussion | [Issue]: Dead code in FmoeTuner.get_1stage_fmoe_func: unreachable `elif` branch and incorrect logical operator. |
| [pull_request #1396](https://github.com/ROCm/aiter/pull/1396) | merged | available | leanAttn softmax fix for spurious data mismatch test failures |
| [pull_request #1405](https://github.com/ROCm/aiter/pull/1405) | merged | available | fix error in fmoe_tuner |
| [pull_request #1407](https://github.com/ROCm/aiter/pull/1407) | merged | available | fused_qk_rope_cat_and_cache_mla: Fix Triton compilation error and batch size constraint and output tensor sizing |
| [pull_request #1408](https://github.com/ROCm/aiter/pull/1408) | merged | available | minor fix for mi355 |
| [pull_request #1412](https://github.com/ROCm/aiter/pull/1412) | merged | available | [fix]: prebuild gen so |
| [issue #1416](https://github.com/ROCm/aiter/issues/1416) | closed | discussion | [Issue]: GLM-4.6 MoE GEMM kernel not supported - crash on inference with 304 experts |
| [pull_request #1423](https://github.com/ROCm/aiter/pull/1423) | closed | available | Fix prebuild for cktile moe kernel |
| [pull_request #1426](https://github.com/ROCm/aiter/pull/1426) | closed | available | CI: Debug Aiter test hang issue on MI355 |
| [pull_request #1430](https://github.com/ROCm/aiter/pull/1430) | merged | available | fix fmoe tune preshuffle error |
| [pull_request #1433](https://github.com/ROCm/aiter/pull/1433) | merged | available | [TRITON] Select correct `fp8_e4m3` type for `gfx950` |
| [pull_request #1438](https://github.com/ROCm/aiter/pull/1438) | merged | available | fix the build error of rtp |
| [pull_request #1439](https://github.com/ROCm/aiter/pull/1439) | merged | available | fix_prebuiild_asm |
| [pull_request #1442](https://github.com/ROCm/aiter/pull/1442) | merged | available | fix fwd_v3 output/lse is nan when kseq=0 and fix qseq >> kseq error |
| [pull_request #1443](https://github.com/ROCm/aiter/pull/1443) | merged | available | fix merging aiter config  |
| [pull_request #1450](https://github.com/ROCm/aiter/pull/1450) | merged | available | Fix issue: Add nhead=128 support to bf16 and align restrictions |
| [pull_request #1454](https://github.com/ROCm/aiter/pull/1454) | closed | file_patches_available | Fix inconsistent tensor shapes between `shuffle_scale_a16w4` and `shuffle_weight_a16w4` |
| [issue #1455](https://github.com/ROCm/aiter/issues/1455) | open | discussion | [Issue]: VLLM_ROCM_USE_AITER_MLA accuracy loss with Kimi DP2TP4 |
| [pull_request #1460](https://github.com/ROCm/aiter/pull/1460) | merged | available | fix merged tuned config error |
| [pull_request #1465](https://github.com/ROCm/aiter/pull/1465) | merged | available | fix all_reduce_fake |
| [pull_request #1466](https://github.com/ROCm/aiter/pull/1466) | closed | file_patches_available | [Update] update dev/perf branch to main branch commit e0fb38e and cherry-pick mla_fix, mmd/fix/fwd_v3 |
| [pull_request #1467](https://github.com/ROCm/aiter/pull/1467) | merged | file_patches_available | [Update] update dev/perf branch to main branch commit 9c2df5 and cherry-pick mla_fix, mmd/fix/fwd_v3 |
| [pull_request #1473](https://github.com/ROCm/aiter/pull/1473) | merged | available | CI: Fix sglang CI test |
| [pull_request #1475](https://github.com/ROCm/aiter/pull/1475) | closed | available | fix fp4 moe aot build |
| [pull_request #1481](https://github.com/ROCm/aiter/pull/1481) | closed | available | [fix]: fused_ar_rms accuracy error |
| [pull_request #1486](https://github.com/ROCm/aiter/pull/1486) | merged | available | [PA](fix): fix format error in str |
| [pull_request #1487](https://github.com/ROCm/aiter/pull/1487) | merged | available | [fix]: fused_ar_rms acc error |
| [pull_request #1488](https://github.com/ROCm/aiter/pull/1488) | merged | available | some fix for support gpt_oss |
| [pull_request #1491](https://github.com/ROCm/aiter/pull/1491) | closed | available | CI: Fix network issues |
| [pull_request #1494](https://github.com/ROCm/aiter/pull/1494) | merged | available | [TRITON] Unit test fixes to la tests and gemm afp4wfp4 |
| [pull_request #1497](https://github.com/ROCm/aiter/pull/1497) | closed | available | Jruan/fix mla nhead128 fp8 |
| [pull_request #1502](https://github.com/ROCm/aiter/pull/1502) | merged | available | [fix] correct return type of fused arnorm fake impl |
| [pull_request #1506](https://github.com/ROCm/aiter/pull/1506) | closed | available | [CK Tile] Fix FMHA LSE calculation and potential division by zero |
| [pull_request #1507](https://github.com/ROCm/aiter/pull/1507) | merged | available | [fix]: local_device_load_rmsnorm acc error |
| [pull_request #1516](https://github.com/ROCm/aiter/pull/1516) | closed | available | bugs fix prebuild=1/2 |
| [pull_request #1518](https://github.com/ROCm/aiter/pull/1518) | merged | available | [fix]: fused_ar_rms interface |
| [pull_request #1520](https://github.com/ROCm/aiter/pull/1520) | merged | available | fix bf16 gemm tune with bias True |
| [pull_request #1522](https://github.com/ROCm/aiter/pull/1522) | merged | available | [fix] fix fused_ar_rmsnorm acc |
| [pull_request #1526](https://github.com/ROCm/aiter/pull/1526) | merged | available | [TRITON] FIX: la tests failing due to commented out kernel |
| [pull_request #1529](https://github.com/ROCm/aiter/pull/1529) | closed | file_patches_available | CI: Fix triton tests issues |
| [pull_request #1535](https://github.com/ROCm/aiter/pull/1535) | merged | available | fix the round mode uncontrollable error |
| [pull_request #1545](https://github.com/ROCm/aiter/pull/1545) | merged | available | main prebuild =1 hot fix |
| [pull_request #1557](https://github.com/ROCm/aiter/pull/1557) | merged | available | fix |
| [pull_request #1563](https://github.com/ROCm/aiter/pull/1563) | closed | available | fix(mla_reduce): fix dispatch |
| [pull_request #1566](https://github.com/ROCm/aiter/pull/1566) | merged | available | [TRITON] fix gluon test skipping logic |
| [pull_request #1567](https://github.com/ROCm/aiter/pull/1567) | merged | available | Fix topk_per_row bug for small context lengths |
| [pull_request #1571](https://github.com/ROCm/aiter/pull/1571) | closed | available | [MLA] MLA fp8 nhead=128 fix  |
| [pull_request #1575](https://github.com/ROCm/aiter/pull/1575) | closed | available | Fix small bugs for benchmark |
| [pull_request #1577](https://github.com/ROCm/aiter/pull/1577) | merged | available | Fix torch 2.9 deepseek-0528 error |
| [pull_request #1581](https://github.com/ROCm/aiter/pull/1581) | merged | available | fix a4w4gemm heuristic impl |
| [pull_request #1583](https://github.com/ROCm/aiter/pull/1583) | closed | available | Fix racing between different devices when read/write combined config … |
| [pull_request #1592](https://github.com/ROCm/aiter/pull/1592) | merged | available | [fix]: dispatch logic of ar_1stage |
| [pull_request #1593](https://github.com/ROCm/aiter/pull/1593) | merged | available | [test]fix racing problem when read/write the merged file at same time by atomic write |
| [pull_request #1603](https://github.com/ROCm/aiter/pull/1603) | closed | file_patches_available | CI: Fix issues in vLLM benchmark |
| [pull_request #1606](https://github.com/ROCm/aiter/pull/1606) | merged | available | Fix MLA issues in the case that nhead=128 and seqlen_q=2 |
| [pull_request #1609](https://github.com/ROCm/aiter/pull/1609) | merged | available | fix type hints mismatch |
| [pull_request #1616](https://github.com/ROCm/aiter/pull/1616) | merged | available | [fix]: Resolve perf regression of fused_ar_rms on MI300 and MI355 |
| [pull_request #1627](https://github.com/ROCm/aiter/pull/1627) | merged | available | Fix ci triton error |
| [pull_request #1630](https://github.com/ROCm/aiter/pull/1630) | closed | available | Pa gluon fix bf16 |
| [pull_request #1631](https://github.com/ROCm/aiter/pull/1631) | merged | available | Fix transpose kernels to use actual tensor strides |
| [pull_request #1643](https://github.com/ROCm/aiter/pull/1643) | merged | available | [fix]: reduce_scatter rollback |
| [pull_request #1652](https://github.com/ROCm/aiter/pull/1652) | merged | available | Fix sink error for asm fmha |
| [pull_request #1657](https://github.com/ROCm/aiter/pull/1657) | merged | available | fix some compile issues with -Werror |
| [pull_request #1658](https://github.com/ROCm/aiter/pull/1658) | merged | available | fixed a bug in rmsnorm quantization fusion kernel and add a unit test |
| [pull_request #1663](https://github.com/ROCm/aiter/pull/1663) | merged | available | fwd v3 hd192 optimize inst alignment for causal mode |
| [pull_request #1666](https://github.com/ROCm/aiter/pull/1666) | merged | available | fix mha bwd golden perf issue |
| [pull_request #1668](https://github.com/ROCm/aiter/pull/1668) | closed | available | update qh128 kernel:fix LSE and R oob error |
| [pull_request #1669](https://github.com/ROCm/aiter/pull/1669) | merged | available | fix(pa_ps): fix pa_ps_asm .co for gfx950 |
| [pull_request #1675](https://github.com/ROCm/aiter/pull/1675) | merged | available | [FIX/CI] Fix ruff CI check |
| [pull_request #1677](https://github.com/ROCm/aiter/pull/1677) | merged | available | [MLA] fake non persistent fix dp causal |
| [pull_request #1686](https://github.com/ROCm/aiter/pull/1686) | merged | available | fixing the fp4 gemm tune script Exception caused by csv title inconsistency with code |
| [pull_request #1688](https://github.com/ROCm/aiter/pull/1688) | merged | available | fix missing return in mha_bwd |
| [pull_request #1691](https://github.com/ROCm/aiter/pull/1691) | merged | available | [PA] Optimize PA Decode Gluon Performance for BF16/FP16 with KV_BLOCK_SIZE=64 and Fix ROCm 7.0 AOT Compilation |
| [pull_request #1694](https://github.com/ROCm/aiter/pull/1694) | merged | available | fix swa case mismatch |
| [pull_request #1701](https://github.com/ROCm/aiter/pull/1701) | merged | available | fix tuner |
| [pull_request #1703](https://github.com/ROCm/aiter/pull/1703) | merged | available | fix llvm issue |
| [pull_request #1705](https://github.com/ROCm/aiter/pull/1705) | merged | available | fix mha bwd build error |
| [pull_request #1707](https://github.com/ROCm/aiter/pull/1707) | merged | available | fix moe bug when pipever=v1 and nblk=64 |
| [pull_request #1708](https://github.com/ROCm/aiter/pull/1708) | merged | available | A16w16 tuner fix |
| [pull_request #1709](https://github.com/ROCm/aiter/pull/1709) | merged | available | [Fix] retune bpreshuffle_gemm to fit new version aiter |
| [pull_request #1710](https://github.com/ROCm/aiter/pull/1710) | merged | available | fix |
| [pull_request #1712](https://github.com/ROCm/aiter/pull/1712) | merged | available | [Fix] Add mutates_args to flash_attn_backward to fix AOTAutograd DDP … |
| [pull_request #1715](https://github.com/ROCm/aiter/pull/1715) | merged | available | Fix compiled_ops argument checking for enum arguments when AITER_JIT_DIR is set |
| [pull_request #1716](https://github.com/ROCm/aiter/pull/1716) | merged | available | fix topk deocde bug in logit value is same |
| [pull_request #1717](https://github.com/ROCm/aiter/pull/1717) | merged | available | [PA] fix: use dynamic FP8 type signature in AOT compilation for MI350 compatibility |
| [pull_request #1725](https://github.com/ROCm/aiter/pull/1725) | merged | available | Update CK to fix compilation error on ROCm 6.4 |
| [pull_request #1726](https://github.com/ROCm/aiter/pull/1726) | merged | available | fix ck_moe_stage1 input |
| [pull_request #1727](https://github.com/ROCm/aiter/pull/1727) | merged | available | Moe fix |
| [pull_request #1738](https://github.com/ROCm/aiter/pull/1738) | closed | available | Fix nt |
| [pull_request #1743](https://github.com/ROCm/aiter/pull/1743) | merged | available | moe tunner fix |
| [pull_request #1752](https://github.com/ROCm/aiter/pull/1752) | merged | available | moe tune fix |
| [pull_request #1756](https://github.com/ROCm/aiter/pull/1756) | merged | available | fix torch compile inductor mode bug, add fake op |
| [pull_request #1757](https://github.com/ROCm/aiter/pull/1757) | closed | available | fix: gemm operator's fake shall follow actual function flow |
| [pull_request #1758](https://github.com/ROCm/aiter/pull/1758) | closed | available | fix mha fwd_v3 kernel repeat loading error |
| [pull_request #1759](https://github.com/ROCm/aiter/pull/1759) | merged | available | fix kernel repeat loading error |
| [pull_request #1761](https://github.com/ROCm/aiter/pull/1761) | merged | available | [Triton] fix get_config |
| [pull_request #1767](https://github.com/ROCm/aiter/pull/1767) | merged | available | fix tune error when N is large |
| [pull_request #1769](https://github.com/ROCm/aiter/pull/1769) | merged | available | fix dynamic_per_group_scaled_quant_perf_drop dure to amd_buffer_coher… |
| [pull_request #1775](https://github.com/ROCm/aiter/pull/1775) | merged | available | fix moe fp4 dual prebuild issues |
| [pull_request #1783](https://github.com/ROCm/aiter/pull/1783) | merged | available | Fix fused qk concat cache mla |
| [pull_request #1786](https://github.com/ROCm/aiter/pull/1786) | merged | available | maybe fix build |
| [pull_request #1788](https://github.com/ROCm/aiter/pull/1788) | merged | available | a8w4 moe fix |
| [pull_request #1792](https://github.com/ROCm/aiter/pull/1792) | merged | available | fix flag |
| [pull_request #1794](https://github.com/ROCm/aiter/pull/1794) | merged | available | [Fix] fix the mha fwd_v3 segment fault in torch.compile(mode="reduce-overhead", fullgraph=True) |
| [pull_request #1796](https://github.com/ROCm/aiter/pull/1796) | closed | available | [WIP] Fix log level configuration based on review feedback |
| [pull_request #1799](https://github.com/ROCm/aiter/pull/1799) | merged | available | fix kv scale load issue |
| [pull_request #1801](https://github.com/ROCm/aiter/pull/1801) | merged | available | test minor fix for gfx950 |
| [pull_request #1803](https://github.com/ROCm/aiter/pull/1803) | closed | file_patches_available | Fix nt |
| [pull_request #1805](https://github.com/ROCm/aiter/pull/1805) | merged | available | [Triton] fix get_config return |
| [pull_request #1806](https://github.com/ROCm/aiter/pull/1806) | merged | available | fix log rccl version |
| [pull_request #1815](https://github.com/ROCm/aiter/pull/1815) | closed | available | [Bug fix] Fix memory access fault when bs >64 in fp8 mqa logits |
| [issue #1819](https://github.com/ROCm/aiter/issues/1819) | open | discussion | [Documentation]: fused_fp8_quant docstrings incorrect |
| [pull_request #1825](https://github.com/ROCm/aiter/pull/1825) | closed | available | Fix mha bwd kernel launch |
| [pull_request #1828](https://github.com/ROCm/aiter/pull/1828) | merged | available | CI: Fix Triton tests on main branch |
| [pull_request #1832](https://github.com/ROCm/aiter/pull/1832) | merged | available | [TRITON] Fixing kv cache layout related comments |
| [pull_request #1834](https://github.com/ROCm/aiter/pull/1834) | merged | available | Fix INT4 QR TP8 boundary condition |
| [pull_request #1837](https://github.com/ROCm/aiter/pull/1837) | closed | available | [TRITON] fix sink_attn error when causal=true |
| [pull_request #1839](https://github.com/ROCm/aiter/pull/1839) | merged | available | [OPUS] fix k-dim acc bug in tiled_mma_adaptor for EXPAND_K > 1 |
| [pull_request #1840](https://github.com/ROCm/aiter/pull/1840) | closed | available | Fix sliding window mtp |
| [pull_request #1841](https://github.com/ROCm/aiter/pull/1841) | merged | available | fix test_gemm_a8w8.py error on gfx942 |
| [pull_request #1842](https://github.com/ROCm/aiter/pull/1842) | merged | available | [OPUS] fix async instruction not supported issue |
| [pull_request #1843](https://github.com/ROCm/aiter/pull/1843) | merged | available | fix(paps): fix support for multi kheads |
| [pull_request #1844](https://github.com/ROCm/aiter/pull/1844) | merged | available | Fix fake_tensor implementation for mha |
| [pull_request #1846](https://github.com/ROCm/aiter/pull/1846) | merged | available | [TRITON][CI] Fix test selection script exit code bug |
| [pull_request #1849](https://github.com/ROCm/aiter/pull/1849) | closed | file_patches_available | CI: Fix RCCL issues in multigpu tests under CPX mode |
| [pull_request #1852](https://github.com/ROCm/aiter/pull/1852) | merged | available | CI: Fix vllm benchmark test |
| [pull_request #1853](https://github.com/ROCm/aiter/pull/1853) | merged | available | fix crash issue on triton `paged_pa_mqa` |
| [pull_request #1854](https://github.com/ROCm/aiter/pull/1854) | closed | file_patches_available | [MLA] fix non-native shape with mtp |
| [pull_request #1860](https://github.com/ROCm/aiter/pull/1860) | merged | available | [OPUS] hot fix check __builtin_amdgcn_raw_ptr_buffer_load_lds support… |
| [pull_request #1861](https://github.com/ROCm/aiter/pull/1861) | merged | available | revert ck fp9 blockwise kernel switch and fix moe regression. |
| [pull_request #1864](https://github.com/ROCm/aiter/pull/1864) | closed | available | Fix: Handle non-aligned K dimension for scale loading in gemm_afp4wfp4 kernel |
| [pull_request #1866](https://github.com/ROCm/aiter/pull/1866) | merged | available | Fix code style after updating Black to 26.1.0 |
| [pull_request #1871](https://github.com/ROCm/aiter/pull/1871) | merged | available | fix moe tuner error |
| [pull_request #1873](https://github.com/ROCm/aiter/pull/1873) | merged | available | [CK_TILE] Fix Int32 Overflow in Deterministic FMHA BWD |
| [pull_request #1878](https://github.com/ROCm/aiter/pull/1878) | merged | available | Fix issues |
| [pull_request #1883](https://github.com/ROCm/aiter/pull/1883) | merged | available | Fix kernel filter patterns in mha_fwd() and mha_varlen_fwd() |
| [pull_request #1891](https://github.com/ROCm/aiter/pull/1891) | merged | available | fix test_fused_fp8_quant |
| [pull_request #1893](https://github.com/ROCm/aiter/pull/1893) | closed | available | fix: pa_decode_gluon import cause ci error |
| [pull_request #1898](https://github.com/ROCm/aiter/pull/1898) | merged | available | fix(paps): fix even divide for multi-khead |
| [pull_request #1899](https://github.com/ROCm/aiter/pull/1899) | merged | available | fix tolerance for large shape for test_fused_add_rmsnorm |
| [pull_request #1908](https://github.com/ROCm/aiter/pull/1908) | merged | available | Fix calculation on number of workgroup per batch and head |
| [pull_request #1925](https://github.com/ROCm/aiter/pull/1925) | closed | available | [FIX] address NaN values in KV cache for unused tokens in paged attention kernel |
| [pull_request #1926](https://github.com/ROCm/aiter/pull/1926) | merged | available | fix mla f8 v3 data sync issue |
| [pull_request #1927](https://github.com/ROCm/aiter/pull/1927) | merged | available | fix aot fp4 moe |
| [pull_request #1937](https://github.com/ROCm/aiter/pull/1937) | closed | available | CI: Fix the issues after mi325 runner migration |
| [pull_request #1938](https://github.com/ROCm/aiter/pull/1938) | merged | available | CI: Fix the issues after mi325 runner migration |
| [pull_request #1939](https://github.com/ROCm/aiter/pull/1939) | closed | available | [OPUS] hot fix half type for med3 before rocm 7 |
| [pull_request #1947](https://github.com/ROCm/aiter/pull/1947) | merged | available | CI: Fix Sglang dummy_grok 403 issue |
| [pull_request #1948](https://github.com/ROCm/aiter/pull/1948) | merged | available | CI: Fix docker ratelimit issues |
| [pull_request #1951](https://github.com/ROCm/aiter/pull/1951) | merged | available | fix(paps): add support for max_split_per_batch |
| [pull_request #1953](https://github.com/ROCm/aiter/pull/1953) | merged | available | fix_register_buffer |
| [pull_request #1955](https://github.com/ROCm/aiter/pull/1955) | closed | file_patches_available | Fix tab/space indentation inconsistency in gemm_a8w8_blockscale_cktile.h |
| [pull_request #1957](https://github.com/ROCm/aiter/pull/1957) | merged | available | fix mha fwd_v3 _s_buff_Q/K/V/D address overflow |
| [pull_request #1962](https://github.com/ROCm/aiter/pull/1962) | merged | available | Minor fix for mla f8 v3 kernel  |
| [pull_request #1965](https://github.com/ROCm/aiter/pull/1965) | merged | available | revert use ck rmsnorm because of residual_out accuracy |
| [pull_request #1966](https://github.com/ROCm/aiter/pull/1966) | merged | available | Fix known issues in mha cpp api |
| [pull_request #1967](https://github.com/ROCm/aiter/pull/1967) | merged | available |  Fix the precision issue of allreduce |
| [pull_request #1971](https://github.com/ROCm/aiter/pull/1971) | merged | available | [OPUS] hot fix async load on rocm-6.4 |
| [pull_request #1993](https://github.com/ROCm/aiter/pull/1993) | merged | available | fix "mem access fault" of custom_all_reduce wm |
| [pull_request #1994](https://github.com/ROCm/aiter/pull/1994) | merged | available | fix rmsnorm2d_fwd api for input.shape[-1] > 8192 |
| [pull_request #1995](https://github.com/ROCm/aiter/pull/1995) | merged | available | Fix multi gpu tests issue |
| [pull_request #1996](https://github.com/ROCm/aiter/pull/1996) | closed | available | Fixed Batched GEMM Benchmark for a16wfp4 - Import and Function Call Fix |
| [pull_request #1997](https://github.com/ROCm/aiter/pull/1997) | merged | available | CI: Fix issues in ATOM tests in forked PRs |
| [pull_request #2007](https://github.com/ROCm/aiter/pull/2007) | merged | available | CI: Fix SGlang dependencies issues. |
| [pull_request #2010](https://github.com/ROCm/aiter/pull/2010) | merged | available | [Fix] Solving the accuracy problem of qwen3-next ptpc with small batc… |
| [pull_request #2011](https://github.com/ROCm/aiter/pull/2011) | merged | available | fix residual_out accuracy of  hip rmsnorm fused add |
| [pull_request #2023](https://github.com/ROCm/aiter/pull/2023) | merged | available | Fix wrong path to the tune script |
| [pull_request #2029](https://github.com/ROCm/aiter/pull/2029) | merged | available | [FIX] fix a16 causal mha bwd case for python api |
| [pull_request #2030](https://github.com/ROCm/aiter/pull/2030) | merged | available | fix: correct duplicate knl_name in mla_asm.csv causing PP8 failure |
| [pull_request #2035](https://github.com/ROCm/aiter/pull/2035) | merged | available | Fix accuracy issues in top-p sampling kernels |
| [pull_request #2041](https://github.com/ROCm/aiter/pull/2041) | merged | available | Rocking/fix benchmark mha fwd |
| [pull_request #2043](https://github.com/ROCm/aiter/pull/2043) | merged | available | Fix qk_norm_rope_cache_quant ut |
| [pull_request #2058](https://github.com/ROCm/aiter/pull/2058) | closed | available | fix aiter.ops.triton.rope import |
| [issue #2061](https://github.com/ROCm/aiter/issues/2061) | open | discussion | [Bug] Custom all-reduce IPC buffers use fixed VA, conflict with torch_memory_saver pause/resume → zombie processes on MI300X |
| [pull_request #2077](https://github.com/ROCm/aiter/pull/2077) | merged | available | [OPUS] Enhance opus.hpp, add moe_sorting_opus, workgroup_barrier, and device tests |
| [pull_request #2078](https://github.com/ROCm/aiter/pull/2078) | merged | available | [TRITON] MXFP4 GEMM fixes |
| [pull_request #2083](https://github.com/ROCm/aiter/pull/2083) | merged | available | CI: fix triton commit to c147f098 |
| [pull_request #2089](https://github.com/ROCm/aiter/pull/2089) | closed | available | Fireworks mla n128 4 b64 c10k fix return lse |
| [pull_request #2090](https://github.com/ROCm/aiter/pull/2090) | closed | available | mla n128 4 b64 c10k fix return lse error |
| [pull_request #2095](https://github.com/ROCm/aiter/pull/2095) | merged | available | [Triton] fix config selection bug for FP4 preshuffled GEMM |
| [pull_request #2100](https://github.com/ROCm/aiter/pull/2100) | merged | available | Fix CI prebuild: use build_ext so kernels are actually compiled |
| [pull_request #2104](https://github.com/ROCm/aiter/pull/2104) | merged | available | fix smoothquant hip kernel exceed int32's maximum. |
| [pull_request #2106](https://github.com/ROCm/aiter/pull/2106) | merged | available | fix mla ps fp8 the kv_seq tail len < 4 nan error |
| [pull_request #2107](https://github.com/ROCm/aiter/pull/2107) | merged | available | [fix]: replace ck_tile by opus in ar |
| [pull_request #2108](https://github.com/ROCm/aiter/pull/2108) | merged | available | Fix triton3.5.1 vllm error in pa_mqa |
| [pull_request #2111](https://github.com/ROCm/aiter/pull/2111) | merged | available | [TRITON] Create script to benchmark attention kernels with shapes of LLM models |
| [pull_request #2117](https://github.com/ROCm/aiter/pull/2117) | merged | available | [TRITON] Sage v2 stride fix |
| [pull_request #2122](https://github.com/ROCm/aiter/pull/2122) | merged | available | [Triton] Fix triton tests fail due to the API changes from Triton upstream |
| [pull_request #2123](https://github.com/ROCm/aiter/pull/2123) | merged | available | CI: Fix OOM issues in ATOM tests |
| [pull_request #2124](https://github.com/ROCm/aiter/pull/2124) | merged | available | support strided gating_score for topk_softmax |
| [pull_request #2128](https://github.com/ROCm/aiter/pull/2128) | merged | available | fix mla_a8w8_qh64_qseqlen4_gqaratio16_ps kv_len < 4 nan error in MI350 |
| [pull_request #2135](https://github.com/ROCm/aiter/pull/2135) | merged | available | fix(ci): Fix pre-sharded lists issues in Aiter tests |
| [pull_request #2137](https://github.com/ROCm/aiter/pull/2137) | merged | available | [fix]: add ep,pp,dp group interface |
| [pull_request #2143](https://github.com/ROCm/aiter/pull/2143) | closed | available | fix: quant dispatch bugs and dead code cleanup in quant.py |
| [pull_request #2145](https://github.com/ROCm/aiter/pull/2145) | merged | available | CI: Fix sglang test failures for non-standard fork names |
| [pull_request #2151](https://github.com/ROCm/aiter/pull/2151) | merged | available | [FIX] address overflow fix on gfx942 for hd128 fmha bwd case |
| [pull_request #2152](https://github.com/ROCm/aiter/pull/2152) | merged | available |  fixes around MoE kernel selection |
| [pull_request #2158](https://github.com/ROCm/aiter/pull/2158) | merged | available | [Triton] Fav3 sage attention mask fix |
| [pull_request #2159](https://github.com/ROCm/aiter/pull/2159) | closed | available | Jim/dev/fix demo |
| [pull_request #2162](https://github.com/ROCm/aiter/pull/2162) | merged | available | [fix]: support dim(-1) allgather |
| [pull_request #2164](https://github.com/ROCm/aiter/pull/2164) | merged | available | [mla] mtp mock fix |
| [pull_request #2166](https://github.com/ROCm/aiter/pull/2166) | merged | available | Revert gemm blockscale kernel config changes causing dpsk-r1 prefill regression |
| [pull_request #2168](https://github.com/ROCm/aiter/pull/2168) | merged | available | fix  mhc build |
| [pull_request #2169](https://github.com/ROCm/aiter/pull/2169) | merged | available | Fix LRU cache pollution causing BLOCK_SIZE_S3 KeyError in gemm_afp4wfp4 |
| [pull_request #2170](https://github.com/ROCm/aiter/pull/2170) | merged | available | Fix batch_prefill dispatch mismatch for sliding window attention models |
| [pull_request #2173](https://github.com/ROCm/aiter/pull/2173) | merged | available | Fix "BLOCK_SIZE_S3 unrecognized" error caused by config reuse |
| [issue #2174](https://github.com/ROCm/aiter/issues/2174) | open | discussion | [Issue]: Index Mismatch Between Main PA Kernel _paged_attention_kernel and Reduce Kernel _paged_attention_ll4mi_reduce_kernel |
| [issue #2176](https://github.com/ROCm/aiter/issues/2176) | open | discussion | [Issue]: Workspace Buffer Pointer Arithmetic in pa_v1 Ignores MTP |
| [pull_request #2183](https://github.com/ROCm/aiter/pull/2183) | merged | available | [CK][FMHA] Fix 32-bit overflow in batch prefill kernel for >4GB KV cache |
| [pull_request #2186](https://github.com/ROCm/aiter/pull/2186) | merged | available | CI: Pin triton to known-good commit to fix Shard 4/6 test failures |
| [pull_request #2189](https://github.com/ROCm/aiter/pull/2189) | merged | available | [FIX] address overflow fix on fmha_bwd of gfx942/gfx950 |
| [pull_request #2190](https://github.com/ROCm/aiter/pull/2190) | closed | available | [TRITON] Qwen3 next unified attention fix |
| [pull_request #2193](https://github.com/ROCm/aiter/pull/2193) | merged | available | Fix to default kernel selection for inter_dim % 128 |
| [issue #2194](https://github.com/ROCm/aiter/issues/2194) | closed | discussion | Silent incorrectness in `fused_moe` with cloned FP4 weights/scales |
| [pull_request #2196](https://github.com/ROCm/aiter/pull/2196) | merged | available | update ck for moe fix |
| [pull_request #2198](https://github.com/ROCm/aiter/pull/2198) | closed | available | [fix]: car 1stage acc error |
| [pull_request #2202](https://github.com/ROCm/aiter/pull/2202) | merged | available | CI: Fix welcome comment permission error |
| [pull_request #2207](https://github.com/ROCm/aiter/pull/2207) | merged | available | Fix resolve eightwarp functional failure in fp8 blockscale |
| [pull_request #2218](https://github.com/ROCm/aiter/pull/2218) | merged | available | fix a4w4 moe decode regression |
| [pull_request #2225](https://github.com/ROCm/aiter/pull/2225) | merged | available | Fix error checking in aiter_hip_common.h |
| [pull_request #2226](https://github.com/ROCm/aiter/pull/2226) | merged | available | fix crash on import if git is missing |
| [issue #2229](https://github.com/ROCm/aiter/issues/2229) | open | discussion | [Issue]: `flash_attn_varlen_func` incorrect results for FP16 + q_len=1 (decode) on gfx942 |
| [pull_request #2234](https://github.com/ROCm/aiter/pull/2234) | closed | available | Enable accuracy test for all models and add threshold checking |
| [pull_request #2243](https://github.com/ROCm/aiter/pull/2243) | merged | available | CI: Fix multi-gpu tests running only one shard instead of all tests |
| [pull_request #2244](https://github.com/ROCm/aiter/pull/2244) | closed | available | [Fix] result after topK becomes 0 caused by error propagation to topK |
| [issue #2247](https://github.com/ROCm/aiter/issues/2247) | closed | discussion | [Issue]: Incorrect MXFP4 mantissa rounding in fp4_utils.py |
| [pull_request #2251](https://github.com/ROCm/aiter/pull/2251) | closed | available | fix fmoe_int8_g1u0_a16 |
| [pull_request #2259](https://github.com/ROCm/aiter/pull/2259) | merged | available | [CK_TILE][FMHA] fix fmha_fwd_args alignment with CK struct update |
| [pull_request #2266](https://github.com/ROCm/aiter/pull/2266) | merged | available | CI: Replace simple inference with accuracy tests in ATOM test workflow |
| [pull_request #2273](https://github.com/ROCm/aiter/pull/2273) | merged | available | fix(attention): restrict ASM paged attention to head_size=128 |
| [pull_request #2286](https://github.com/ROCm/aiter/pull/2286) | merged | available | fix by disable code path for https://github.com/ROCm/aiter/pull/2279 |
| [pull_request #2296](https://github.com/ROCm/aiter/pull/2296) | closed | available | [fix]: car warpreduce and ag dispatch |
| [pull_request #2307](https://github.com/ROCm/aiter/pull/2307) | closed | available | Fix gfx950 triton test failures: invalid JSON config and tight tolerances |
| [pull_request #2309](https://github.com/ROCm/aiter/pull/2309) | closed | file_patches_available | Fix mp_tuner exception handling that silently drops tuning results |
| [pull_request #2317](https://github.com/ROCm/aiter/pull/2317) | merged | available | [Triton] Fix bench_mha |
| [pull_request #2318](https://github.com/ROCm/aiter/pull/2318) | closed | available | Fix MoE dispatch for Quark W4A6 models (MXFP4 weights with QuantType.No) |
| [pull_request #2319](https://github.com/ROCm/aiter/pull/2319) | merged | available | mla nps fp8 mode get_meta_param avoid  kv_tail_len < max_seqlen_q and fix nhead=128 reduce mgc |
| [pull_request #2322](https://github.com/ROCm/aiter/pull/2322) | merged | available | fix fmoe_int8_g1u0_a16 |
| [pull_request #2323](https://github.com/ROCm/aiter/pull/2323) | merged | available | fix pa_mqa_logits cdna version |
| [pull_request #2328](https://github.com/ROCm/aiter/pull/2328) | merged | available | Fix OOB GU scales access in 64x128 kernels |
| [pull_request #2334](https://github.com/ROCm/aiter/pull/2334) | merged | available | [CI][CK_TILE] Update CK and fix fmha_fwd arg init |
| [pull_request #2335](https://github.com/ROCm/aiter/pull/2335) | merged | available | fix(gemm_a8w8_bpreshuffle): pass splitK/KBatch to CK kernels |
| [issue #2343](https://github.com/ROCm/aiter/issues/2343) | open | discussion | [Bug]: GPU memory access fault with AITER CK MoE FP4 kernel + Expert Parallelism on MI355X (Kimi-K2.5-MXFP4) |
| [pull_request #2346](https://github.com/ROCm/aiter/pull/2346) | merged | available | fix(car): shfl and ag dispatch |
| [pull_request #2348](https://github.com/ROCm/aiter/pull/2348) | closed | available | fix moe fp8 several bugs |
| [pull_request #2355](https://github.com/ROCm/aiter/pull/2355) | closed | available | Fix ASM I8 GEMM: split the M dimension into chunks that keep all offsets within 32-bit. |
| [pull_request #2358](https://github.com/ROCm/aiter/pull/2358) | merged | available | Fix use-after-free in cktile blockscale GEMM x_scale handling |
| [pull_request #2363](https://github.com/ROCm/aiter/pull/2363) | merged | available | fix test_mla_persistent.py split kv reference error when max_seq_q != 1  |
| [pull_request #2373](https://github.com/ROCm/aiter/pull/2373) | merged | available | [FIX] fix igemm 4GB oob bug |
| [pull_request #2379](https://github.com/ROCm/aiter/pull/2379) | merged | available | Fix MHA bwd numeric issue |
| [pull_request #2381](https://github.com/ROCm/aiter/pull/2381) | merged | available | [Bugfix] fix use after free issue in moe_sorting_fwd |
| [pull_request #2383](https://github.com/ROCm/aiter/pull/2383) | closed | available | CI: Skip perftest profiling in CI to speed up correctness tests |
| [pull_request #2384](https://github.com/ROCm/aiter/pull/2384) | merged | available | [OPUS] tiled scaled MFMA and mfma_adaptor_swap_ab fixes |
| [pull_request #2393](https://github.com/ROCm/aiter/pull/2393) | merged | available | [TRITON] fix TILE_SIZE pow2 error if block_size is not pow2 |
| [pull_request #2399](https://github.com/ROCm/aiter/pull/2399) | merged | available | Fix build CK pipeline |
| [pull_request #2401](https://github.com/ROCm/aiter/pull/2401) | closed | available | Fix kernel map collision on MGPU context |
| [pull_request #2403](https://github.com/ROCm/aiter/pull/2403) | merged | available | [TRITON] Fix unit tests on `gfx950` |
| [issue #2407](https://github.com/ROCm/aiter/issues/2407) | open | discussion | FP8 Triton GEMM severe performance regression on N=2112, 4096 shapes (gfx950) |
| [issue #2410](https://github.com/ROCm/aiter/issues/2410) | open | discussion | bench_mla_decode crashes with --model deepseek: randint from=1 >= to=1 |
| [issue #2424](https://github.com/ROCm/aiter/issues/2424) | open | discussion | [Issue]: fused_moe uses wrong quantizations for mxfp4 |
| [pull_request #2431](https://github.com/ROCm/aiter/pull/2431) | merged | available | fix tuned fmoe |
| [pull_request #2434](https://github.com/ROCm/aiter/pull/2434) | merged | file_patches_available | Fix GEMM test failures and retune with latest triton |
| [pull_request #2438](https://github.com/ROCm/aiter/pull/2438) | merged | available | fix moe stage2 tune config |
| [pull_request #2444](https://github.com/ROCm/aiter/pull/2444) | merged | available | Fix: use pull_request_target for PR welcome comment on forked PRs |
| [pull_request #2447](https://github.com/ROCm/aiter/pull/2447) | closed | available | Fix GPU memory access fault in CK MoE FP4 kernel with Expert Parallelism |
| [pull_request #2457](https://github.com/ROCm/aiter/pull/2457) | closed | available | fix: MoE dispatch for Quark W4A6 models (MXFP4 weights with QuantType.No) |
| [pull_request #2462](https://github.com/ROCm/aiter/pull/2462) | merged | available | fix ck moe fp8 several bugs. |
| [pull_request #2463](https://github.com/ROCm/aiter/pull/2463) | merged | available | fix moe gemm tuned config |
| [pull_request #2464](https://github.com/ROCm/aiter/pull/2464) | closed | available | Fixing two cascading bugs when running the CK MoE tuner |
| [pull_request #2466](https://github.com/ROCm/aiter/pull/2466) | merged | available | Fix CKTile blockscale GEMM to read strides from tensor metadata |
| [pull_request #2471](https://github.com/ROCm/aiter/pull/2471) | merged | available | Fix precision bug and add gelu kernels for 64x256 |
| [pull_request #2475](https://github.com/ROCm/aiter/pull/2475) | closed | available | Fix asm ar |
| [pull_request #2476](https://github.com/ROCm/aiter/pull/2476) | closed | available | fix: asm ar single test err |
| [pull_request #2477](https://github.com/ROCm/aiter/pull/2477) | merged | available | CI: fix dubious ownership for sglang checkout |
| [pull_request #2478](https://github.com/ROCm/aiter/pull/2478) | closed | available | Fix GPU memory access fault in CK MoE FP4 kernel with Expert Parallelism |
| [pull_request #2482](https://github.com/ROCm/aiter/pull/2482) | merged | available | fix(gemm): add EVEN_MN heuristic to restore vectorized store in gemm_… |
| [issue #2484](https://github.com/ROCm/aiter/issues/2484) | open | discussion | [Bug] Step-3.5-Flash-FP8 via vLLM fails on ROCm AITER MoE with missing swiglustep |
| [pull_request #2489](https://github.com/ROCm/aiter/pull/2489) | closed | available | Fix CPU/GPU device mismatch in _yarn_linear_ramp_mask |
| [pull_request #2491](https://github.com/ROCm/aiter/pull/2491) | merged | available | [TRITON] Fix unit tests on `gfx950` - part 2 |
| [pull_request #2498](https://github.com/ROCm/aiter/pull/2498) | merged | available | Add ctypes C-ABI error bridging to prevent worker crashes during kern… |
| [pull_request #2500](https://github.com/ROCm/aiter/pull/2500) | merged | available | [Bugfix] fix use after free issue in moe_sorting_opus_fwd |
| [pull_request #2507](https://github.com/ROCm/aiter/pull/2507) | merged | available | Fix data overwrite problem in asm fmoe 1stage kernels for mi350 |
| [pull_request #2508](https://github.com/ROCm/aiter/pull/2508) | closed | available | fix: align ck_moe_stage1 split-K tmp_out buffer with CK kernel  |
| [pull_request #2511](https://github.com/ROCm/aiter/pull/2511) | closed | available | test: add profiler regression guard for HIP graph replay |
| [issue #2515](https://github.com/ROCm/aiter/issues/2515) | open | discussion | GemmTuner fails on 76/92 BF16 shapes on gfx950 — ASM tile constraints and grid overflow |
| [issue #2517](https://github.com/ROCm/aiter/issues/2517) | open | discussion | [Bug] mha_batch_prefill returns all-zeros when KV cache > 8.4M pages (int32 overflow in CK element_space_size) |
| [pull_request #2518](https://github.com/ROCm/aiter/pull/2518) | merged | available | [Misc][Bugfix][Perf] Remove redundant bpreshuffle tuner, fix type hints warnings, add GLM-5 tuned configs |
| [issue #2519](https://github.com/ROCm/aiter/issues/2519) | open | discussion | gfx1250: asm_gemm_a16w16 crashes with 'get_heuristic_kernel not find kernel for bf16gemm' |
| [pull_request #2520](https://github.com/ROCm/aiter/pull/2520) | merged | available | [BUG] Fix ck-tile blockscale GEMM to use the current HIP stream |
| [pull_request #2522](https://github.com/ROCm/aiter/pull/2522) | merged | available | Update gfx942 PA PS kernels and write stride_scale_blk in asm_pa |
| [pull_request #2523](https://github.com/ROCm/aiter/pull/2523) | merged | available | fix tensor_address_log |
| [pull_request #2526](https://github.com/ROCm/aiter/pull/2526) | merged | available | [FIX] fix a8w8 asm kernel  ks>1 mismatch |
| [pull_request #2529](https://github.com/ROCm/aiter/pull/2529) | closed | available | Update pa kernel for case when all unused kv are filled with nan |
| [pull_request #2531](https://github.com/ROCm/aiter/pull/2531) | merged | available | Revert "Fix data overwrite problem in asm fmoe 1stage kernels for mi350" |
| [pull_request #2547](https://github.com/ROCm/aiter/pull/2547) | closed | available | fix: ck_moe_stage1 split-K buffer overflow from padding scatter (alternative to #2508) |
| [issue #2548](https://github.com/ROCm/aiter/issues/2548) | closed | discussion | [Bug] ctypes ffi_type modules fail to load: undefined symbol _ZTVN5torch8autograd12AutogradMetaE |
| [pull_request #2551](https://github.com/ROCm/aiter/pull/2551) | merged | available | (alternative to #2508) Fix/splitk tmp_out undersized buffer avoid double-zeroing |
| [pull_request #2553](https://github.com/ROCm/aiter/pull/2553) | merged | available | fix tests not supported in mi355 |
| [pull_request #2555](https://github.com/ROCm/aiter/pull/2555) | merged | available | Fix some benchmark scripts so that they generate the output CSVs |
| [pull_request #2557](https://github.com/ROCm/aiter/pull/2557) | merged | available | Avoid an AttributeError in bench_moe_align_block_size.py |
| [pull_request #2562](https://github.com/ROCm/aiter/pull/2562) | merged | available | Fix nondeterministic RNG in test_fused_mxfp4_quant |
| [pull_request #2564](https://github.com/ROCm/aiter/pull/2564) | merged | available | fix(hip): launch FMHA Philox, sampling, and MM kernels on current stream |
| [pull_request #2565](https://github.com/ROCm/aiter/pull/2565) | closed | available | Unify FlyDSL W4A4/G1U0 updates and tuning fixes |
| [pull_request #2567](https://github.com/ROCm/aiter/pull/2567) | merged | available | Fix FlyDSL split-k HGEMM correctness and precision issues |
| [pull_request #2569](https://github.com/ROCm/aiter/pull/2569) | merged | available | Update gfx950 PA PS kernels and wire stride_scale_blk in asm_pa |
| [pull_request #2571](https://github.com/ROCm/aiter/pull/2571) | merged | available | fix: del asm layernorm |
| [pull_request #2575](https://github.com/ROCm/aiter/pull/2575) | merged | available | Fix _gluon_deepgemm_fp8_paged_mqa_logits instr_shape compatibility |
| [issue #2576](https://github.com/ROCm/aiter/issues/2576) | closed | discussion | [BUG] fused_moe `moe_sorting_dispatch_policy` wrong type |
| [pull_request #2582](https://github.com/ROCm/aiter/pull/2582) | closed | available | fix(moe_sorting): keep workspace tensor alive during CK launch  |
| [pull_request #2586](https://github.com/ROCm/aiter/pull/2586) | merged | available | Fix: Numerical Accuracy in `allreduce_fusion_kernel_1stage` |
| [pull_request #2587](https://github.com/ROCm/aiter/pull/2587) | merged | available | Fix precision issue for 32x256 kernel, attempt #3 |
| [pull_request #2593](https://github.com/ROCm/aiter/pull/2593) | merged | available | Fix bench_pa_prefill STR_DTYPE_TO_TORCH_DTYPE import issue |
| [pull_request #2603](https://github.com/ROCm/aiter/pull/2603) | merged | available | fix: split asm_topksoftmax into separate module to fix ctypes JIT build (#2548) |
| [pull_request #2605](https://github.com/ROCm/aiter/pull/2605) | closed | available | fix: replace hardcoded /opt/rocm paths with ROCM_HOME env var |
| [pull_request #2607](https://github.com/ROCm/aiter/pull/2607) | merged | available | fix(car): write mode dispatch |
| [issue #2608](https://github.com/ROCm/aiter/issues/2608) | closed | discussion | [Issue][CK] batch prefill int32 overflow assert aborts server when page_size=1 and KV cache > 4GB |
| [pull_request #2610](https://github.com/ROCm/aiter/pull/2610) | open | available | [TRITON] Fix pa_decode_gluon temporary_output dtype contract mismatch |
| [pull_request #2611](https://github.com/ROCm/aiter/pull/2611) | merged | available | Fix group topk dispatch for glm5 |
| [pull_request #2637](https://github.com/ROCm/aiter/pull/2637) | merged | available | fix stride check  error in fused_qk_norm_group_quant |
| [pull_request #2638](https://github.com/ROCm/aiter/pull/2638) | merged | available | fix(car): craph capture err |
| [pull_request #2641](https://github.com/ROCm/aiter/pull/2641) | merged | available | [CK_TILE] Temporarily remove batch prefill KV cache overflow asserts |
| [pull_request #2642](https://github.com/ROCm/aiter/pull/2642) | merged | available | fix: enable MXFP4 MoE at TP=4/8 via CKTile a4w4 kernels and quant fixes |
| [pull_request #2644](https://github.com/ROCm/aiter/pull/2644) | closed | available | Fix BF16 MoE kernel OOB access on padded/sentinel rows |
| [pull_request #2645](https://github.com/ROCm/aiter/pull/2645) | merged | available | fix(ck_gemm): fix multi-arch build targeting and kernel dispatch across all CK GEMM modules |
| [pull_request #2654](https://github.com/ROCm/aiter/pull/2654) | merged | available | quick fix typo |
| [pull_request #2655](https://github.com/ROCm/aiter/pull/2655) | merged | available | [FIX] fix ck tile shim perf eval in mha bwd v3 |
| [issue #2656](https://github.com/ROCm/aiter/issues/2656) | open | discussion | Accuracy regression in DeepSeek-R1-MXFP4 (KV FP8) on MI35x after commit a56b520 in SGLang |
| [pull_request #2660](https://github.com/ROCm/aiter/pull/2660) | merged | available | fix: Remove hardcoded hipconfig path in `get_hip_version` for TheRock compatibility |
| [pull_request #2662](https://github.com/ROCm/aiter/pull/2662) | merged | available | fix tuner when accelerator error occurs |
| [pull_request #2664](https://github.com/ROCm/aiter/pull/2664) | closed | available | fix(setup.py): accept FlyDSL dev/rc builds when version matches pinned release |
| [pull_request #2665](https://github.com/ROCm/aiter/pull/2665) | closed | available | Fix Accuracy regression in DeepSeek-R1-MXFP4 (KV FP8) on MI35x |
| [pull_request #2673](https://github.com/ROCm/aiter/pull/2673) | merged | available | [TRITON] Adapt Model Benchmarking Scripts to the New `bench_mha.py` CLI |
| [pull_request #2679](https://github.com/ROCm/aiter/pull/2679) | merged | available | fix hip_call for launch  and  asm a8w8 splitk |
| [pull_request #2688](https://github.com/ROCm/aiter/pull/2688) | merged | available | [TRITON] fix torch.compile graph break in arch_info.get_arch() |
| [pull_request #2689](https://github.com/ROCm/aiter/pull/2689) | merged | available | fix config for moe silu_64x25 |
| [pull_request #2690](https://github.com/ROCm/aiter/pull/2690) | merged | available | fix fmoe_bf16_blockscaleFp8_g1u1_vs_ps_silu_32x128 |
| [pull_request #2693](https://github.com/ROCm/aiter/pull/2693) | merged | available | fix fused_dynamic_mxfp4_quant_moe_sort dispatch |
| [issue #2694](https://github.com/ROCm/aiter/issues/2694) | open | discussion | [Issue]: Incorrect package version numbering |
| [pull_request #2702](https://github.com/ROCm/aiter/pull/2702) | merged | available | Fix release workflow: runner labels, Docker username, setuptools_scm |
| [pull_request #2719](https://github.com/ROCm/aiter/pull/2719) | merged | available | [CK] Fix ck moe splitk module jit and retune |
| [pull_request #2723](https://github.com/ROCm/aiter/pull/2723) | merged | available | Fix Triton MoE GEMM shared memory exhaustion by reducing stage count |
| [pull_request #2735](https://github.com/ROCm/aiter/pull/2735) | merged | available | Revert "fix(car): craph capture err" |
| [pull_request #2736](https://github.com/ROCm/aiter/pull/2736) | open | available | fix gdr for vllm |
| [pull_request #2737](https://github.com/ROCm/aiter/pull/2737) | closed | available | Revert max_size from 1GB to 128MB to fix KV cache regression |
| [pull_request #2738](https://github.com/ROCm/aiter/pull/2738) | merged | available | fix moe splitk aot and jit |
| [pull_request #2744](https://github.com/ROCm/aiter/pull/2744) | merged | available | fix: silence false warning in fmha_fwd_v3 when use_asm_v3 is disabled |
| [pull_request #2745](https://github.com/ROCm/aiter/pull/2745) | merged | available | fix(car): sglang prefill launch error kernel |
| [pull_request #2750](https://github.com/ROCm/aiter/pull/2750) | merged | available | [TRITON] Fix `test_moe_routing_sigmoid_top1_fused` reference implementation tie-breaking |
| [pull_request #2759](https://github.com/ROCm/aiter/pull/2759) | merged | available | Fix fused_dynamic_mxfp4_quant_moe_sort_hip err in EP |
| [pull_request #2763](https://github.com/ROCm/aiter/pull/2763) | merged | available | [fix](cache): add eps to avoid dividing zero |
| [pull_request #2764](https://github.com/ROCm/aiter/pull/2764) | merged | available | [Triton] Fix Flash Attention Graph capture issues |
| [pull_request #2766](https://github.com/ROCm/aiter/pull/2766) | merged | available | Fix fused_gemm_a8w8_blockscale_a16w16 unit test failures |
| [issue #2768](https://github.com/ROCm/aiter/issues/2768) | open | discussion | [Bug] uint32 offset overflow in MLA decode ASM kernel for seqlen > 8M |
| [pull_request #2777](https://github.com/ROCm/aiter/pull/2777) | merged | available | [FLYDSL] Fix flyc recompile issue for `hgemm` and `gdr` |
| [issue #2780](https://github.com/ROCm/aiter/issues/2780) | open | discussion | [Issue]: torch_compile_guard defaults to mutates_args="unknown", causing torch.compile crash for gemm_a4w4 |
| [pull_request #2781](https://github.com/ROCm/aiter/pull/2781) | closed | available | Add mutates_args=[] to gemm_a4w4 torch_compile_guard to fix torch.compile crash (fix for #2780) |
| [pull_request #2782](https://github.com/ROCm/aiter/pull/2782) | closed | available | [FlyDSL MOE] fix _fq suffix compatibility in kernel name parsing |
| [pull_request #2784](https://github.com/ROCm/aiter/pull/2784) | merged | available | Fix LDS Exhaustion in `fused_gemm_afp4wfp4_a16w16` for ASYNC_COPY Enabled |
| [pull_request #2785](https://github.com/ROCm/aiter/pull/2785) | merged | available | [FIx]walkaround invalid kernels in moe tunner |
| [pull_request #2790](https://github.com/ROCm/aiter/pull/2790) | open | available | fix(pa_mqa_logits): handle ChunkQ > heads-per-GPU for high tensor parallelism (TP>=8) |
| [pull_request #2796](https://github.com/ROCm/aiter/pull/2796) | merged | available | Update gfx942&gfx950 PA PS kernels and write stride_scale_page in asm_pa |
| [pull_request #2803](https://github.com/ROCm/aiter/pull/2803) | merged | available | [fix] remove glm5 triton tuned gemm |
| [pull_request #2805](https://github.com/ROCm/aiter/pull/2805) | merged | available | [fix] fix compare error |
| [pull_request #2808](https://github.com/ROCm/aiter/pull/2808) | merged | available | fix(mha_bwd): pass independent strides for do in _bwd_preprocess |
| [pull_request #2809](https://github.com/ROCm/aiter/pull/2809) | merged | available | Fix a8w8 flydsl tune |
| [pull_request #2810](https://github.com/ROCm/aiter/pull/2810) | merged | available | [FIX] fix lse address compute |
| [pull_request #2811](https://github.com/ROCm/aiter/pull/2811) | merged | available | [CK_TILE] Fix bpreshuffle compile failure due to stale CShuffleEpilogueProblem arg |
| [pull_request #2827](https://github.com/ROCm/aiter/pull/2827) | closed | available | fix(flydsl): add tile_m=16 support to FlyDSL stage1 kernel registry for fp4 |
| [pull_request #2829](https://github.com/ROCm/aiter/pull/2829) | merged | available | Fix sliding window mtp |
| [pull_request #2831](https://github.com/ROCm/aiter/pull/2831) | merged | available | [Fix]Fix moe tuner bug that tile_m and block_m not aligned in stage1. |
| [issue #2832](https://github.com/ROCm/aiter/issues/2832) | closed | discussion | [Bug] CI Tests failing on multiple PR's |
| [pull_request #2833](https://github.com/ROCm/aiter/pull/2833) | merged | available | [FIX] fix other lse addr compute issue in fmha bwd v3 |
| [pull_request #2839](https://github.com/ROCm/aiter/pull/2839) | closed | available | fix(build): add missing c10/hip/HIPException.h include in gated_rmsnorm_quant_kernels.cu |
| [pull_request #2846](https://github.com/ROCm/aiter/pull/2846) | merged | available | [release/v0.1.12] Remove C10_HIP_KERNEL_LAUNCH_CHECK (Lingpeng's preferred fix) |
| [pull_request #2847](https://github.com/ROCm/aiter/pull/2847) | merged | available | CI: To fix prebuild image issue |
| [pull_request #2848](https://github.com/ROCm/aiter/pull/2848) | merged | available | CI: fix pre-check signal lookup for labeled PR runs |
| [pull_request #2850](https://github.com/ROCm/aiter/pull/2850) | closed | available | fix(flydsl): support AOT cache generation without GPUs |
| [pull_request #2851](https://github.com/ROCm/aiter/pull/2851) | merged | available | ci(release): add manylinux2_28+ROCm builder path with auditwheel gate (fixes #2843 long-term) |
| [pull_request #2856](https://github.com/ROCm/aiter/pull/2856) | merged | available | Dev/aot fix |
| [pull_request #2862](https://github.com/ROCm/aiter/pull/2862) | closed | available | Bump CK for a stride fix in CKTile Block-Scale GEMM |
| [pull_request #2866](https://github.com/ROCm/aiter/pull/2866) | closed | available | [Bug] pa_mqa_logits: mask OOB stores on OutLogits_buffer (fix MI355X DSV32 MTP MAF) |
| [pull_request #2867](https://github.com/ROCm/aiter/pull/2867) | merged | available | Fix Correction Issues in `batched_gemm_a8w8` for ASYNC_COPY Enabled |
| [pull_request #2876](https://github.com/ROCm/aiter/pull/2876) | merged | available | CI: Raise atom-test accuracy step timeout to 90 minutes |
| [pull_request #2877](https://github.com/ROCm/aiter/pull/2877) | merged | available | Fix FlyDSL split-k barrier synchronization issue |
| [issue #2882](https://github.com/ROCm/aiter/issues/2882) | closed | discussion | [TRITON][CI] Fix `test_pa_decode.py` flakiness in `gfx942` |
| [pull_request #2890](https://github.com/ROCm/aiter/pull/2890) | merged | available | Fix 2-stage fused_allreduce_rmsnorm memory ordering |
| [pull_request #2891](https://github.com/ROCm/aiter/pull/2891) | open | available | [Bug] Default value of ChunkQ in deepgemm could lead to divided_by_0 error  |
| [pull_request #2893](https://github.com/ROCm/aiter/pull/2893) | merged | available | fix(fmha): support >4GB KV cache in batch prefill via runtime dispatch |
| [pull_request #2897](https://github.com/ROCm/aiter/pull/2897) | merged | available | CI: Fix Aiter installation issues in sglang downstream test |
| [pull_request #2898](https://github.com/ROCm/aiter/pull/2898) | open | available | Fix CK 2stages MoE (always use BK1 = 16) |
| [pull_request #2900](https://github.com/ROCm/aiter/pull/2900) | merged | available | Fix: correct mxfp4  for K not divisible by 256 |
| [pull_request #2901](https://github.com/ROCm/aiter/pull/2901) | merged | available | Fix top_k_per_row_prefill err when batched_token_numm > 4096 |
| [pull_request #2906](https://github.com/ROCm/aiter/pull/2906) | closed | available | fix edge cases |
| [pull_request #2907](https://github.com/ROCm/aiter/pull/2907) | closed | available | [MLA] Fix qh128 ASM nullptr write; enable native qh128 fp8 on gfx950	 |
| [pull_request #2908](https://github.com/ROCm/aiter/pull/2908) | closed | available | Revert "Fix sliding window mtp (#2829)" |
| [pull_request #2909](https://github.com/ROCm/aiter/pull/2909) | merged | available | Revert "Fix sliding window mtp (#2829)" |
| [pull_request #2916](https://github.com/ROCm/aiter/pull/2916) | merged | available | fix mhc device |
| [pull_request #2929](https://github.com/ROCm/aiter/pull/2929) | closed | available | Fix branch |
| [pull_request #2933](https://github.com/ROCm/aiter/pull/2933) | merged | available | fix tuner test and add more test |
| [pull_request #2936](https://github.com/ROCm/aiter/pull/2936) | closed | available | [gluon][pa_mqa_logits] memory-safety: mask all OutLogits buffer_store lanes (does NOT fix long-context accuracy) |
| [pull_request #2937](https://github.com/ROCm/aiter/pull/2937) | merged | available | [FIX] Update fmha bwd recompile kernel for sbhd layout |
| [pull_request #2940](https://github.com/ROCm/aiter/pull/2940) | merged | available | fix num_stages in `test_ff_a16w16_fused.py` to account for irregular shapes |
| [issue #2941](https://github.com/ROCm/aiter/issues/2941) | closed | discussion | [Track v0.1.14] Fix AiterCustomAllreduce HIP graph capture invalidation (SGLang #23580) |
| [pull_request #2943](https://github.com/ROCm/aiter/pull/2943) | closed | available | Make `rmsnorm2d_fwd` Handle Strided Higher-Rank Inputs Safely |
| [pull_request #2947](https://github.com/ROCm/aiter/pull/2947) | closed | available | fused_moe: avoid gfx942 CK stage2 OOB crash for large E/model_dim configs |
| [pull_request #2954](https://github.com/ROCm/aiter/pull/2954) | merged | available | Fix indexing in cp_gather_indexer_k_quant_cache |
| [pull_request #2955](https://github.com/ROCm/aiter/pull/2955) | closed | available | fix comments |
| [pull_request #2956](https://github.com/ROCm/aiter/pull/2956) | merged | available | fix gptoss moe aot |
| [pull_request #2963](https://github.com/ROCm/aiter/pull/2963) | merged | available | Fix mhc_post accuracy and optimize perfmance on small M |
| [pull_request #2964](https://github.com/ROCm/aiter/pull/2964) | closed | available | [TRITON] Fix: Prevent null pointer dereference with empty descale tensors |
| [pull_request #2970](https://github.com/ROCm/aiter/pull/2970) | closed | available | [Kernel][Perf][Bugfix] gfx950 MiniMax-M2.5 FP8 MoE: fix 1-stage ASM d… |
| [pull_request #2978](https://github.com/ROCm/aiter/pull/2978) | merged | available | Fix mhc_pre_big_fuse's accuracy because of loading synchronization |
| [pull_request #2980](https://github.com/ROCm/aiter/pull/2980) | merged | available | [Bugfix] Suppress pandas FutureWarning and fix pybind11 type hint mismatch |
| [pull_request #2983](https://github.com/ROCm/aiter/pull/2983) | merged | available | [MLA] Fix nhead=32 non-persistent decode crash on gfx950 |
| [pull_request #2986](https://github.com/ROCm/aiter/pull/2986) | closed | available | [Bugfix] Fix TypeError for per_1x128 FP8 blockscale path on gfx950 with ntok <= 32 |
| [issue #2996](https://github.com/ROCm/aiter/issues/2996) | closed | discussion | bf16 MLA decode-stage1 silently produces wrong outputs at page_size > 1 (no _ps kernel shipped) |
| [pull_request #3002](https://github.com/ROCm/aiter/pull/3002) | merged | available | ci(nightly): fix wheel/image ABI mismatch + 0-test false-pass (run 25202894144) |
| [pull_request #3005](https://github.com/ROCm/aiter/pull/3005) | merged | available | [Silo] Bulk merge: kernel fixes and features (SplitK, MoE fixes, Qwen3-Next, pa_mqa OOB) |
| [pull_request #3013](https://github.com/ROCm/aiter/pull/3013) | closed | available | fix(mla): bypass fp8 qseqlen2 kernel precision issue on gfx950 |
| [pull_request #3019](https://github.com/ROCm/aiter/pull/3019) | merged | available | Fix batched_model_benchmark_shapes returning hidden/intermediate sizes swapped |
| [pull_request #3032](https://github.com/ROCm/aiter/pull/3032) | merged | available | fix(batch_prefill): OOB page table read fix + regression tests (AICK-1171) |
| [pull_request #3033](https://github.com/ROCm/aiter/pull/3033) | merged | available | Fix sqrsum store race condition in mhc_pre_gemm_sqrsum_kernel |
| [pull_request #3049](https://github.com/ROCm/aiter/pull/3049) | merged | available | [Hotfix] aiter/__init__: do not swallow import errors on Linux (fixes silent rms*/quant*/gemm* truncation) |
| [pull_request #3050](https://github.com/ROCm/aiter/pull/3050) | merged | available | Fix CK MoE split-k dispatch for blockscale FP8 |
| [pull_request #3061](https://github.com/ROCm/aiter/pull/3061) | closed | available | [bug] reproducer for pa_*.co block_id truncation at 65,536 |
| [pull_request #3068](https://github.com/ROCm/aiter/pull/3068) | merged | file_patches_available | sync branch fix_cp_gather_indexer_cache with main |
| [pull_request #3069](https://github.com/ROCm/aiter/pull/3069) | closed | available | [draft] Fix MLA decode: zero-init splitK accumulators to avoid uninit reads |
| [pull_request #3070](https://github.com/ROCm/aiter/pull/3070) | merged | available | Fix dsink bf16 noise in Triton MHA one-kernel backward |
| [pull_request #3078](https://github.com/ROCm/aiter/pull/3078) | merged | available | fix: fix out-of-bounds issue in rope under concurrent scenarios，fix interleaved fused_rope_rms_2way cos/sin out-of-bounds access |
| [pull_request #3084](https://github.com/ROCm/aiter/pull/3084) | merged | available | CI: fix SGLang model path lookup |
| [pull_request #3088](https://github.com/ROCm/aiter/pull/3088) | merged | available | fix code styles |
| [pull_request #3089](https://github.com/ROCm/aiter/pull/3089) | merged | available | fix format with black to pass CI |
| [issue #3095](https://github.com/ROCm/aiter/issues/3095) | closed | discussion | [Issue]: [MLA] All bf16 PS decode paths silently produce wrong output at page_size>1 on gfx950 (and a related vLLM page_size=1 fault) |
| [pull_request #3098](https://github.com/ROCm/aiter/pull/3098) | merged | available | CI: add opt-in ATOM full accuracy label |
| [pull_request #3118](https://github.com/ROCm/aiter/pull/3118) | merged | available | fix tuning test |
| [pull_request #3119](https://github.com/ROCm/aiter/pull/3119) | closed | available | Qwen3.5 dev fix 27b head shape support |
| [pull_request #3124](https://github.com/ROCm/aiter/pull/3124) | merged | available | Fix address overflow extra issue |
| [pull_request #3125](https://github.com/ROCm/aiter/pull/3125) | merged | available | [FLYDSL] Fix GDR decode indexing error |
| [pull_request #3128](https://github.com/ROCm/aiter/pull/3128) | merged | available | hsa/gfx942/mla: fix BF16 mla_qh8 LDS size + add FP8 mla_qh8 kernel |
| [pull_request #3132](https://github.com/ROCm/aiter/pull/3132) | merged | available | [Triton] Add s_barrier to sync waves after writing expert hist |
| [issue #3139](https://github.com/ROCm/aiter/issues/3139) | open | discussion | [Issue]: fmha_v3 MI300/ kernel set hangs MI325X at large prefill (KIQ fence timeout / SMU stuck); routing to MI308/ hsacos works cleanly |
| [pull_request #3141](https://github.com/ROCm/aiter/pull/3141) | merged | available | fix flydsl issue about cannot import name 'fly_values' flydsl.compiler.protocol |
| [pull_request #3142](https://github.com/ROCm/aiter/pull/3142) | merged | available | Fix adapt diff head shape |
| [pull_request #3149](https://github.com/ROCm/aiter/pull/3149) | closed | available | [Gluon] Fix MFMA instr_shape for Triton version compatibility |
| [pull_request #3154](https://github.com/ROCm/aiter/pull/3154) | merged | available | [TRITON] Fix bug in `bench_gmm.py` |
| [issue #3172](https://github.com/ROCm/aiter/issues/3172) | open | discussion | fused_qk_rmsnorm crashes under torch.compile: 'float' object has no attribute 'size' (blocks Kimi-K2.5-MXFP4) |
| [pull_request #3173](https://github.com/ROCm/aiter/pull/3173) | closed | available | fix(fused_qk_rmsnorm): register Python dispatcher as torch custom op |
| [issue #3177](https://github.com/ROCm/aiter/issues/3177) | closed | discussion | [v0.1.14 blocker] PR #2958 broke aiter.fused_qk_rmsnorm public API for ATOM positional callers |
| [pull_request #3182](https://github.com/ROCm/aiter/pull/3182) | merged | available | fix gather mem violation |
| [pull_request #3184](https://github.com/ROCm/aiter/pull/3184) | merged | available | fix deepseek v4 padding issue |
| [pull_request #3189](https://github.com/ROCm/aiter/pull/3189) | merged | available | [custom_all_reduce] qknorm_allreduce_fusion_kernel_2stage: grid-strided loop, drop 80-token cap |
| [pull_request #3199](https://github.com/ROCm/aiter/pull/3199) | closed | available | [Perf] Add MiniMax-M2.5 GEMM and FMoE tuning configs with doweight_stage1=0 dispatch fix |
| [pull_request #3206](https://github.com/ROCm/aiter/pull/3206) | closed | available | [Perf] Add MiniMax-M2.5 GEMM and FMoE tuning configs with doweight_stage1=0 dispatch key fix |
| [pull_request #3211](https://github.com/ROCm/aiter/pull/3211) | merged | available | fix(pa): support block_id > 65535 in ASM paged-attention kernels (#3062) |
| [pull_request #3219](https://github.com/ROCm/aiter/pull/3219) | merged | available | Fix: surface AITER import errors on Linux |
| [pull_request #3220](https://github.com/ROCm/aiter/pull/3220) | merged | available | Fix checkclose and refactor tuner |
| [issue #3221](https://github.com/ROCm/aiter/issues/3221) | open | discussion | [Bug] PR #3174 breaks DeepSeek-V3.2 (NSA) on AMD MI35x with triton 3.4.x: unconditional `from triton.experimental.gluon` import in fp8_mqa_logits.py |
| [pull_request #3223](https://github.com/ROCm/aiter/pull/3223) | merged | available | fix mi350 bf16gemm issue when m is not multiple of 16 |
| [issue #3227](https://github.com/ROCm/aiter/issues/3227) | open | discussion | [Bug] GPT-OSS SwiGLU MXFP4 routes to unsupported CK2stages codegen |
| [pull_request #3233](https://github.com/ROCm/aiter/pull/3233) | merged | available | Fix TP4 bf16 MLA persistent dispatch |
| [pull_request #3242](https://github.com/ROCm/aiter/pull/3242) | closed | available | [Bugfix] Fix op schema for fmha_v3_fowd and gemm_a16w16 |
| [pull_request #3243](https://github.com/ROCm/aiter/pull/3243) | open | available | [FIX] fmha bwd test coverage |
| [pull_request #3245](https://github.com/ROCm/aiter/pull/3245) | merged | available | fix gather high concurrency fault |
| [pull_request #3250](https://github.com/ROCm/aiter/pull/3250) | merged | available | cpp_extension: fix crash if compiler is not found |
| [pull_request #3254](https://github.com/ROCm/aiter/pull/3254) | closed | available | feat(flydsl): two-stage a16w4 MoE GEMM — Python API, correctness fixes, tests |
| [pull_request #3273](https://github.com/ROCm/aiter/pull/3273) | merged | available | Fix install_triton.sh |
| [pull_request #3278](https://github.com/ROCm/aiter/pull/3278) | merged | available | [bugfix] fix mhc split-k acc_sq mask |
| [pull_request #3288](https://github.com/ROCm/aiter/pull/3288) | merged | available | [Bugfix] a16w16 splitk: per-stream semaphore workspace to avoid deadlock |
| [pull_request #3289](https://github.com/ROCm/aiter/pull/3289) | merged | available | Fix flaky dropout tests |
| [issue #3291](https://github.com/ROCm/aiter/issues/3291) | open | discussion | [MLA] Kimi-Linear-48B-A3B incoherent in cudagraph mode on vLLM 0.19 + ROCm AITER MLA |
| [pull_request #3295](https://github.com/ROCm/aiter/pull/3295) | closed | available | repro(pa-asm): standalone reproducer for fp8 PA OOB at bs=128, qlen=3 |
| [pull_request #3296](https://github.com/ROCm/aiter/pull/3296) | merged | available | CI: Sync ATOM accuracy model config |
| [pull_request #3300](https://github.com/ROCm/aiter/pull/3300) | merged | available | CI: add MoE perf regression check (bench_moe) |
| [pull_request #3303](https://github.com/ROCm/aiter/pull/3303) | merged | available | Fix FlyDSL MoE AOT bias cache coverage |
| [pull_request #3310](https://github.com/ROCm/aiter/pull/3310) | merged | available | Fix fp8 sparse MLA folded batch mapping |
| [pull_request #3313](https://github.com/ROCm/aiter/pull/3313) | merged | available | Zhimding/fix aot moe pad 0522 |
| [pull_request #3331](https://github.com/ROCm/aiter/pull/3331) | merged | available | [Optest] Fix test_moe.py activation cli arg parse |
| [pull_request #3342](https://github.com/ROCm/aiter/pull/3342) | merged | available | Revert "Zhimding/fix aot moe pad 0522" |
| [pull_request #3355](https://github.com/ROCm/aiter/pull/3355) | open | available | [gluon gemm_afp4wfp4] Fix data access pattern to remove redundant data loads |
| [issue #3360](https://github.com/ROCm/aiter/issues/3360) | closed | discussion | [Issue]: `/tmp/aiter_configs/` file i/o race conditions |
| [pull_request #3365](https://github.com/ROCm/aiter/pull/3365) | merged | available | Revert "Fix TP4 bf16 MLA persistent dispatch (#3233)"-MI355 mla bf16 nhead32,1 go through m32x4 kernel |
| [issue #3366](https://github.com/ROCm/aiter/issues/3366) | closed | discussion | Regression: DeepSeek-V3.2 GSM8K accuracy 0.955 → 0.760 on MI35x rocm700 after #3148 (Optimised dynamic per group scaled quant v2) |
| [issue #3368](https://github.com/ROCm/aiter/issues/3368) | open | discussion | AITER needs better downstream performance regression CI tests on popular models like Kimi k2.6 before downstream cuts new releases / downstream upgrades AITER versions |
| [pull_request #3373](https://github.com/ROCm/aiter/pull/3373) | merged | available | Flydsl update fix dynmaic layout; use fx.ptr for kernels not using layout |
| [pull_request #3375](https://github.com/ROCm/aiter/pull/3375) | merged | available | fix(dist): DP-attention CUDAGraph capture compatibility |
| [pull_request #3377](https://github.com/ROCm/aiter/pull/3377) | merged | available | flydsl moe: EP reduce path with masked gather + tuned-key fix |
| [pull_request #3382](https://github.com/ROCm/aiter/pull/3382) | merged | available | [OPUS]fix opus_gemm mono version m align assert error |
| [pull_request #3385](https://github.com/ROCm/aiter/pull/3385) | merged | available | Fix flydsl chunk_gdn_h aot failure |
| [pull_request #3387](https://github.com/ROCm/aiter/pull/3387) | merged | available | [CK] Fix Submodule Pin after CK Re-Syncing with rocm-libraries |
| [pull_request #3388](https://github.com/ROCm/aiter/pull/3388) | merged | available | fix(gradlib): use string data keys in opus_gemm_all_sols |
| [pull_request #3390](https://github.com/ROCm/aiter/pull/3390) | merged | available | Fix causal mask grid and TFLOPS for gfx950 FMHA fwd v3 |
| [pull_request #3391](https://github.com/ROCm/aiter/pull/3391) | merged | available | Fix HK MLA decode fwd: per-batch output bounds check + reduce-time per-tile split cap |
| [pull_request #3393](https://github.com/ROCm/aiter/pull/3393) | merged | available | [FIX] AITER_LOG_MORE=2 |
| [pull_request #3395](https://github.com/ROCm/aiter/pull/3395) | closed | available | Fix reduce scatter when dim != 0 |
| [pull_request #3397](https://github.com/ROCm/aiter/pull/3397) | merged | available | fix: normalize CSV line endings (CRLF → LF) to match .gitattributes |
| [pull_request #3401](https://github.com/ROCm/aiter/pull/3401) | merged | available | [FLYDSL MOE] fix MoE accuracy with openning pad |
| [pull_request #3410](https://github.com/ROCm/aiter/pull/3410) | closed | available | [Bugfix]Fix varctx scheduling in pa_mqa_logits benchmark. |
| [pull_request #3411](https://github.com/ROCm/aiter/pull/3411) | merged | available | [Triton] mhc fix |
| [pull_request #3412](https://github.com/ROCm/aiter/pull/3412) | closed | available | [Bugfix] Enable MXFP4 MoE at TP=4/8 via CKTile a4w4 kernels and quant fixes |
| [pull_request #3413](https://github.com/ROCm/aiter/pull/3413) | closed | available | [OPUS][BUGFIX] drain lgkmcnt(0) at producer barriers in flatmm_splitk |
| [pull_request #3416](https://github.com/ROCm/aiter/pull/3416) | merged | available | Fix causal f8 mha kernel to properly support causal mask |
| [pull_request #3417](https://github.com/ROCm/aiter/pull/3417) | merged | available | Fix mhc_pre_big_fuse accuracy issue in rocm7.2.3 |
| [pull_request #3420](https://github.com/ROCm/aiter/pull/3420) | closed | available | [WIP] Fix code based on review comment |
| [pull_request #3424](https://github.com/ROCm/aiter/pull/3424) | merged | available | [triton-mha] hint head-stride div-by-8 for vectorized global load |
| [pull_request #3432](https://github.com/ROCm/aiter/pull/3432) | closed | available | Fix FlyDSL bf16 GEMM tuned CSV kernel names |
| [pull_request #3440](https://github.com/ROCm/aiter/pull/3440) | merged | available | ci(release): install flydsl from AMD mirror + fix install_triton.sh dpkg/pipefail |
| [pull_request #3441](https://github.com/ROCm/aiter/pull/3441) | merged | available | ci: Kimi-K2.5-MXFP4 downstream accuracy gates for AITER (ATOM + vLLM + SGLang) on MI350X |
| [pull_request #3445](https://github.com/ROCm/aiter/pull/3445) | merged | available | [OPUS]opus_gemm acc fix |
| [pull_request #3449](https://github.com/ROCm/aiter/pull/3449) | merged | available | Fix moe topk gating test |
| [pull_request #3451](https://github.com/ROCm/aiter/pull/3451) | merged | available | Fix Q UE8M0 quant and require fp32 LN params in fused DSv3.2 indexer kernel |
| [pull_request #3467](https://github.com/ROCm/aiter/pull/3467) | closed | available | [EXPERIMENT] Kimi CI gates + cherry-pick DSv3.2 indexer fix (#3451) — verify V3.2 passes |
| [issue #3471](https://github.com/ROCm/aiter/issues/3471) | closed | discussion | [Issue]: fmoe_bf16_blockscaleFp8_g1u1_vs_silu_32x384 on gfx950 writes out-of-bounds |
| [pull_request #3473](https://github.com/ROCm/aiter/pull/3473) | closed | available | ci(atom-downstream): fix MiniMax-M2.7 via HSA_NO_SCRATCH_RECLAIM |
| [pull_request #3474](https://github.com/ROCm/aiter/pull/3474) | merged | available | ci(atom-downstream): fix MiniMax-M2.7 via HSA_NO_SCRATCH_RECLAIM |
| [pull_request #3478](https://github.com/ROCm/aiter/pull/3478) | merged | available | fix(dist): route fused qknorm through compile guard |
| [pull_request #3479](https://github.com/ROCm/aiter/pull/3479) | merged | available | fix(dist): route fused qknorm through compile guard |
| [pull_request #3483](https://github.com/ROCm/aiter/pull/3483) | closed | available | [fix](moe): align MoE dims to 256 with real-dim pad in fmoe path |
| [pull_request #3490](https://github.com/ROCm/aiter/pull/3490) | merged | available | [Triton] GFX12 import fix |
| [pull_request #3492](https://github.com/ROCm/aiter/pull/3492) | merged | available |  Enabled stride-aware KV-cache block dim for non-contiguous layouts for fused_qk_norm_rope_cache_pts_quant_shuffle() |
| [pull_request #3493](https://github.com/ROCm/aiter/pull/3493) | closed | available | Add MiniMax-M2.7 MI325X (gfx942) tuned configs + fix fmoe tuner crash |
| [issue #3496](https://github.com/ROCm/aiter/issues/3496) | closed | discussion | [Issue]: Multi-GPU crash with native qh64 fp8 persistent MLA kernel (mla_a8w8_qh64_qseqlen1_gqaratio64_v3_ps) |
| [pull_request #3498](https://github.com/ROCm/aiter/pull/3498) | merged | available | fix(triton/decode): honor real paged KV block stride (support non-contiguous cache) |
| [pull_request #3505](https://github.com/ROCm/aiter/pull/3505) | closed | available | test(moe_2stage): add gpt-oss legacy cases with strict accuracy check |
| [pull_request #3509](https://github.com/ROCm/aiter/pull/3509) | merged | available | fix gpt oss unified attention unbounded error |
| [pull_request #3510](https://github.com/ROCm/aiter/pull/3510) | merged | available | enable DeepSeek-V3.2 accuracy in sglang downstream test |
| [pull_request #3514](https://github.com/ROCm/aiter/pull/3514) | merged | available | Fix: add missing end_sync barrier in cross_device_reduce_1stage |
| [issue #3515](https://github.com/ROCm/aiter/issues/3515) | closed | discussion | [BUG] Random coredump in custom all-reduce with SGLang + large CUDA graph + long prompt (Qwen3.5-397B-FP8) |
| [pull_request #3518](https://github.com/ROCm/aiter/pull/3518) | merged | available | fix(moe): route SwiGLU MXFP4 unshuffled weights to CK-Tile instead of CK2stages |
| [pull_request #3523](https://github.com/ROCm/aiter/pull/3523) | closed | available | ci(sglang-downstream): add GLM-5-MXFP4 accuracy gate |
| [pull_request #3524](https://github.com/ROCm/aiter/pull/3524) | merged | available | Fix OPUS warning on gfx1250 |
| [pull_request #3528](https://github.com/ROCm/aiter/pull/3528) | merged | available | Fix dsv4_rotate(Hadamard) and top_k_per_row oon wave32 |
| [pull_request #3530](https://github.com/ROCm/aiter/pull/3530) | merged | available | add torch compile guard + tdm descriptor fix in routing.py |
| [pull_request #3532](https://github.com/ROCm/aiter/pull/3532) | closed | available | fix(moe-tune): bound registration-barrier deadlock + harden tune() reporting; add opt-in tuning depth |
| [pull_request #3538](https://github.com/ROCm/aiter/pull/3538) | closed | available | fix(flydsl_moe_stage1): pre-zero output when inter_dim_pad > 0 |
| [pull_request #3554](https://github.com/ROCm/aiter/pull/3554) | merged | available | fix multithread_reduce_max_dpp on gfx1250 |
| [pull_request #3556](https://github.com/ROCm/aiter/pull/3556) | open | available | Fix e8m0 conversion to fp32 |
| [pull_request #3571](https://github.com/ROCm/aiter/pull/3571) | closed | available | ci(sglang-downstream): add MoRI EP accuracy gate (guards moe_kernels stage-2 reduce) |
| [pull_request #3572](https://github.com/ROCm/aiter/pull/3572) | merged | available | fix(ci): build multi-Python wheels and publish versioned S3 manifest |
| [pull_request #3574](https://github.com/ROCm/aiter/pull/3574) | closed | available | Fix FlyDSL MoE heuristic split metadata |
| [pull_request #3582](https://github.com/ROCm/aiter/pull/3582) | merged | available | [gfx1250][FlyDSL] Add Ragged-M OOB Support for PTPC FP8 GEMM |
| [pull_request #3589](https://github.com/ROCm/aiter/pull/3589) | merged | available | grouped moe gfx1250: fix fast-path perf regressions |
| [pull_request #3601](https://github.com/ROCm/aiter/pull/3601) | merged | available | [TRITON] Fix Assert in Triton `fused_kv_cache` |
| [pull_request #3604](https://github.com/ROCm/aiter/pull/3604) | closed | available | fix deepgemm_fp8_paged_mqa_logits kernel input parameter mismatch issue |
| [pull_request #3617](https://github.com/ROCm/aiter/pull/3617) | closed | available | Fix pa_mqa_logits MI300X divide-by-zero for small TileQCount |
| [pull_request #3622](https://github.com/ROCm/aiter/pull/3622) | merged | available | Fix opus gemm aiter check |
| [pull_request #3624](https://github.com/ROCm/aiter/pull/3624) | merged | available | fix |
| [pull_request #3633](https://github.com/ROCm/aiter/pull/3633) | merged | available | [Fix] fix MI355 mha fwd_v3 hd192x128 kernel wait LDS bug |
| [issue #3635](https://github.com/ROCm/aiter/issues/3635) | open | discussion | [Issue]: compilation hangs when building DeepSeek V3.2 using AITER_JIT_DIR |
| [pull_request #3640](https://github.com/ROCm/aiter/pull/3640) | merged | available | Enabled stride-aware KV-cache block dim for non-contiguous layouts for fused_qk_norm_rope_cache_pts_quant_shuffle() part 2 |
| [pull_request #3641](https://github.com/ROCm/aiter/pull/3641) | merged | available | [Gluon][GFX950][MLA] Fix mla decode accuracy issue with empty kv split |
| [pull_request #3654](https://github.com/ROCm/aiter/pull/3654) | merged | available | [fix](gemm): fix hang issue for gpt-oss |
| [pull_request #3656](https://github.com/ROCm/aiter/pull/3656) | merged | available | Fix fmoe run config quant align |
| [pull_request #3658](https://github.com/ROCm/aiter/pull/3658) | merged | available | [Sampling] Fix HSA OOB in TopP/TopKTopPSamplingFromProbKernel |
| [pull_request #3663](https://github.com/ROCm/aiter/pull/3663) | merged | available | [fix](gemm): fix hang issue |
| [pull_request #3664](https://github.com/ROCm/aiter/pull/3664) | merged | available | [fix](gemm): fix hang issue |
| [pull_request #3675](https://github.com/ROCm/aiter/pull/3675) | merged | available | minimax qknorm ar fusion fix |
| [pull_request #3677](https://github.com/ROCm/aiter/pull/3677) | merged | available | fix fused MoE padded-token NaNs by zeroing quant output for zero rout… |
| [pull_request #3682](https://github.com/ROCm/aiter/pull/3682) | closed | available | Fix the mla bf16 16mx4 kernel random nan error in MI350 |
| [pull_request #3684](https://github.com/ROCm/aiter/pull/3684) | merged | available | fix(opus): guard gfx942 bf16ws splitk reduce |
| [pull_request #3697](https://github.com/ROCm/aiter/pull/3697) | merged | available | use stride check |
| [pull_request #3701](https://github.com/ROCm/aiter/pull/3701) | merged | available | Temporary GPT OSS MoE tuning fix |
| [pull_request #3705](https://github.com/ROCm/aiter/pull/3705) | merged | available | fix(fmoe): correct 1-stage tuner data-key mapping; surface worker errors |
| [pull_request #3706](https://github.com/ROCm/aiter/pull/3706) | open | available | [fix](pa): add prebuild for pa_ps |
| [pull_request #3708](https://github.com/ROCm/aiter/pull/3708) | merged | available | [gfx1250] fix flydsl moe jit bug |
| [pull_request #3711](https://github.com/ROCm/aiter/pull/3711) | merged | available | [Triton] Fix flaky graph capture tests |
| [pull_request #3713](https://github.com/ROCm/aiter/pull/3713) | merged | available | fix: no-copy-in DP collectives in CUDA graph via real warmup collective |
| [pull_request #3714](https://github.com/ROCm/aiter/pull/3714) | merged | available | fix(mhc): pass i_os=0 in the async_load callsite #3648 missed |
| [pull_request #3716](https://github.com/ROCm/aiter/pull/3716) | merged | available | CI: run ATOM 8-GPU accuracy on MI35X runner |
| [issue #3723](https://github.com/ROCm/aiter/issues/3723) | closed | discussion | [Bug] fmha_v3_bwd fails with BF16/FP16 tensors on ROCm: Cannot access data pointer |
| [issue #3724](https://github.com/ROCm/aiter/issues/3724) | open | discussion | [Bug] FlashAttention backward crashes with BF16/FP16 on ROCm: tensor .data_ptr() returns None despite contiguous storage |
| [pull_request #3734](https://github.com/ROCm/aiter/pull/3734) | merged | available | [Triton] Fix gather_kv_b_proj OOM |
| [pull_request #3735](https://github.com/ROCm/aiter/pull/3735) | merged | available | [fix] route fused_qknorm_allreduce through compile guard |
| [issue #3737](https://github.com/ROCm/aiter/issues/3737) | open | discussion | [Issue]: batched_gemm_a16wfp4 split-K path reads out of bounds / returns garbage for small M on gfx950 |
| [pull_request #3741](https://github.com/ROCm/aiter/pull/3741) | merged | available | [fused_moe] Fix crash for Deepseek v4 moe   "RuntimeError: Unsupported scales/output dtype!" |
| [pull_request #3744](https://github.com/ROCm/aiter/pull/3744) | merged | available | [fix] correct the fake register of fused_allreduce_rmsnorm_quant |
| [pull_request #3760](https://github.com/ROCm/aiter/pull/3760) | merged | available | Fix hardcoded CU count in MLA/indexer Triton kernels |
| [pull_request #3764](https://github.com/ROCm/aiter/pull/3764) | merged | available | Fix FlyDSL type-closure incompatibility in mixed MoE kernels |
| [pull_request #3766](https://github.com/ROCm/aiter/pull/3766) | open | available | Fix batched_gemm_a16wfp4 split-K garbage output / OOB for small M |
| [pull_request #3771](https://github.com/ROCm/aiter/pull/3771) | closed | available | fix: disable EP topk-1 strip |
| [pull_request #3773](https://github.com/ROCm/aiter/pull/3773) | merged | available | Fix/topk decode dispatch seqlen |
| [pull_request #3782](https://github.com/ROCm/aiter/pull/3782) | merged | available | fix(pa): launch MTP ASM with block table batch |
| [pull_request #3793](https://github.com/ROCm/aiter/pull/3793) | merged | available | fix: load fused-SWA batch_id_per_token as int32, not int64 |
| [pull_request #3796](https://github.com/ROCm/aiter/pull/3796) | merged | available | hip mhc : fix async waitcnt and  tune gfx12xx config |
| [pull_request #3805](https://github.com/ROCm/aiter/pull/3805) | merged | available | fix(fmoe tune): dedup fused/non-fused stage1 separately  |
| [pull_request #3811](https://github.com/ROCm/aiter/pull/3811) | merged | available | [FlyDSL]fix mxf8 support in mix mx 2stage pipeline |
| [pull_request #3812](https://github.com/ROCm/aiter/pull/3812) | closed | available | [FlyDSL] Fix MoE 2-stage bf16 weight buffer overflow for weights >4GiB |
| [pull_request #3818](https://github.com/ROCm/aiter/pull/3818) | closed | available | Flydsl moe 4gib fix |
| [pull_request #3819](https://github.com/ROCm/aiter/pull/3819) | merged | available | ci: fix Triton wheel default ROCm fallback |
| [issue #3824](https://github.com/ROCm/aiter/issues/3824) | closed | discussion | [Bug] ck_tile FMHA `mha_batch_prefill` paged-KV gather: 32-bit *address* overflow at high GPU base addresses |
| [issue #3830](https://github.com/ROCm/aiter/issues/3830) | open | discussion | [Feature]: Nightly multinode Distributed Inferencing Integration Accuracy Testing on Popular Models with Inference Engines (SGLang/vLLM) (ideally with Pollara NICs) |
| [pull_request #3838](https://github.com/ROCm/aiter/pull/3838) | merged | available | Fix stale IPC addresses by pinning graph-captured tensors |
| [pull_request #3839](https://github.com/ROCm/aiter/pull/3839) | closed | available | [jit] Rebuild a module when its prebuilt .so lacks the running GPU arch (fixes gfx1201 crash) |
| [pull_request #3841](https://github.com/ROCm/aiter/pull/3841) | merged | available | [MLA] Support strided q_nope in fused QK RoPE cache for prefill&decode |
| [issue #3846](https://github.com/ROCm/aiter/issues/3846) | open | discussion | [gfx1201/RDNA4] reshape_and_cache SIGSEGVs: JIT loader imports wrong-arch prebuilt module_cache.so instead of rebuilding for the running GPU |
| [pull_request #3855](https://github.com/ROCm/aiter/pull/3855) | merged | available | [Bugfix] Fix MLA metadata reduce_partial_map worst-case over-allocation OOM |
| [pull_request #3862](https://github.com/ROCm/aiter/pull/3862) | closed | available | fix(fmoe): correct padded SEPARATED w13 in bf16 CK-Tile gate-up |
| [pull_request #3880](https://github.com/ROCm/aiter/pull/3880) | merged | available | [PERF] fix: Correct AR 1stage Gating Condition |
| [pull_request #3883](https://github.com/ROCm/aiter/pull/3883) | merged | available | Revert "Fix stale IPC addresses by pinning graph-captured tensors" |
| [pull_request #3884](https://github.com/ROCm/aiter/pull/3884) | merged | available | [RadeonFlow] accu fix + clean |
| [pull_request #3887](https://github.com/ROCm/aiter/pull/3887) | merged | available | [RadeonFlow] fix: mxfp4 tuned config lock to manually selected ones |
| [pull_request #3894](https://github.com/ROCm/aiter/pull/3894) | closed | available | Fix/kv shuffle fp8 scale |
| [pull_request #3896](https://github.com/ROCm/aiter/pull/3896) | closed | available | Fix HIP fp8 paged-attention kPerHead scale OOB page fault. |
| [pull_request #3904](https://github.com/ROCm/aiter/pull/3904) | merged | available | [RadeonFlow] max_m / round_up fix  |
| [pull_request #3905](https://github.com/ROCm/aiter/pull/3905) | closed | available | Fix gfx1250 gather MoE scheduling |
| [pull_request #3906](https://github.com/ROCm/aiter/pull/3906) | closed | available | Fix gfx1250 gather MoE scheduling |
| [issue #3909](https://github.com/ROCm/aiter/issues/3909) | closed | discussion | [Regression] DeepSeek-R1-0528-MXFP4 MoE ~8-9% regression on gfx950 |
| [pull_request #3910](https://github.com/ROCm/aiter/pull/3910) | closed | available | Fix gfx950 fp8 persistent MLA folded dispatch |
| [pull_request #3913](https://github.com/ROCm/aiter/pull/3913) | merged | available | flydsl: gfx942 FP8 MQA logits indexer kernel (+ Triton FN/FNUZ fix) |
| [pull_request #3918](https://github.com/ROCm/aiter/pull/3918) | merged | available | Fix aot deadlock |
| [pull_request #3928](https://github.com/ROCm/aiter/pull/3928) | merged | available | fix(quick_all_reduce): make flag sync CUDA-graph-safe |
| [pull_request #3929](https://github.com/ROCm/aiter/pull/3929) | merged | available | fix: fix gemma_norm for backward-compatibility |
| [issue #3933](https://github.com/ROCm/aiter/issues/3933) | closed | discussion | [Issue]: fused_moe mxfp4 (afp8/wfp4) stage1 `..._w2_gui_xcd4_fp8` kernel accuracy issue |
| [pull_request #3934](https://github.com/ROCm/aiter/pull/3934) | merged | available | [test] test_topk_plain: parametrize sweep to fix collection-time OOM |
| [pull_request #3956](https://github.com/ROCm/aiter/pull/3956) | closed | available | [Triton/Gluon] fix(triton): support gfx1201 unified attention within LDS limits |
| [issue #3964](https://github.com/ROCm/aiter/issues/3964) | open | discussion | [Issue]: CK stage2 fp4 MoE kernel returns non-finite output (nan/inf) for M<=4 on gfx950 (a4w4 per_1x32) |
| [pull_request #3973](https://github.com/ROCm/aiter/pull/3973) | closed | available | [CK] Fix MoE 2-stage dispatch for non-128-divisible inter_dim |
| [pull_request #3977](https://github.com/ROCm/aiter/pull/3977) | merged | available | [fix] correct the fake register of fused_allreduce_rmsnorm_quant |
| [pull_request #3984](https://github.com/ROCm/aiter/pull/3984) | merged | available | Revert "fix: enable MXFP4 MoE at TP=4/8 via CKTile a4w4 kernels and quant fixes" |
| [pull_request #3988](https://github.com/ROCm/aiter/pull/3988) | merged | available | MI350 MLA PS mode BF16 case support address over 32bit and fix the random nan error |
| [pull_request #3989](https://github.com/ROCm/aiter/pull/3989) | closed | available | add assertion for oob check |
| [pull_request #3992](https://github.com/ROCm/aiter/pull/3992) | merged | available | [Bugfix] fix mxfp4 kernel even round method |
| [pull_request #3997](https://github.com/ROCm/aiter/pull/3997) | merged | available | fix(fused_moe): require KBatch >= 2 for block-fp8 split-k |
| [issue #3999](https://github.com/ROCm/aiter/issues/3999) | open | discussion | [Regression] EP MoE tuned FMoE configs not picked up after #3377 (topk -= int(is_ep) breaks tuned-config lookup, e.g. GLM-4.7 tuned for topk=8 looked up as topk=7) |
| [pull_request #4000](https://github.com/ROCm/aiter/pull/4000) | closed | available | fix: optimize MXFP4 a4w4 MoE dispatch for MiniMax-M2.1-MXFP4 |
| [pull_request #4007](https://github.com/ROCm/aiter/pull/4007) | closed | available | fix(topk): add __threadfence before cross-block barrier in radix_kern… |
| [issue #4012](https://github.com/ROCm/aiter/issues/4012) | closed | discussion | [BugFix] MI355x gpt-oss e2e accuracy drop. |
| [pull_request #4014](https://github.com/ROCm/aiter/pull/4014) | merged | available | fix(rope): use PAIR_VEC_SIZE cos/sin loads in fused_rope_rms_1way_kernel |
| [pull_request #4019](https://github.com/ROCm/aiter/pull/4019) | closed | available | fix: increase check_signal.sh retry budget from 5 to 60 attempts |
| [pull_request #4022](https://github.com/ROCm/aiter/pull/4022) | merged | available | [RadeonFlow] a4w4 mxfp4 MoE separated-path correctness + Kimi-K2.5 TP=2 aux shape |
| [pull_request #4024](https://github.com/ROCm/aiter/pull/4024) | merged | available | [TRITON][GFX1250] Fix 3d KV-split issue |
| [pull_request #4030](https://github.com/ROCm/aiter/pull/4030) | merged | available | fix(test): align mxfp4 reference to RNE on non-gfx950 |
| [pull_request #4031](https://github.com/ROCm/aiter/pull/4031) | merged | available | [OPUS] Fix layout_shifted dropping compile-time shift N under runtime addition |
| [issue #4032](https://github.com/ROCm/aiter/issues/4032) | open | discussion | [gfx950] Fused MoE NaN at M=1 with `block_m=16` (`ck_moe_stage1`, fp8 `per_1x128`) — clean input → NaN out |
| [pull_request #4034](https://github.com/ROCm/aiter/pull/4034) | merged | available | fix gfx1250 naming style |
| [pull_request #4035](https://github.com/ROCm/aiter/pull/4035) | merged | available | fix asm mha mxfp8 |
| [pull_request #4037](https://github.com/ROCm/aiter/pull/4037) | merged | available | fix(gemm): clean name in asm gemm |
| [pull_request #4041](https://github.com/ROCm/aiter/pull/4041) | closed | available | [fix](moe): fix the accuracy M=1 in qwen3.5 |
| [pull_request #4045](https://github.com/ROCm/aiter/pull/4045) | merged | available | [RadeonFlow] Fix/mxfp4 moe epilog lds aux cleanup |
| [pull_request #4046](https://github.com/ROCm/aiter/pull/4046) | merged | available | CI: move SGLang accuracy jobs to nightly |
| [pull_request #4047](https://github.com/ROCm/aiter/pull/4047) | merged | available | [opus] Fix Opus MoE atomic fallback |
| [issue #4050](https://github.com/ROCm/aiter/issues/4050) | open | discussion | [Regression]: Deepseek-R1 fusedMoE configs causing perf regression |
| [pull_request #4051](https://github.com/ROCm/aiter/pull/4051) | merged | available | [BugFix] Fix get_dtype_fp8 to always return the correct fp8 dtype on MI300 |
| [pull_request #4063](https://github.com/ROCm/aiter/pull/4063) | merged | available | fix(moe): keep fp32 per-token scale layout for 2-stage asm stage1 |
| [pull_request #4064](https://github.com/ROCm/aiter/pull/4064) | merged | available | [Gluon] [MI35X] Fix mqa CI failure |
| [pull_request #4066](https://github.com/ROCm/aiter/pull/4066) | merged | available | fix(dist): remove in-function import from traced fused_allreduce_rmsnorm_quant |
| [pull_request #4067](https://github.com/ROCm/aiter/pull/4067) | closed | available | tile_m oob support |
| [pull_request #4069](https://github.com/ROCm/aiter/pull/4069) | closed | available | [fix] fix attribute error |
| [pull_request #4070](https://github.com/ROCm/aiter/pull/4070) | merged | available | fix max_fp8 from 240 to 448 for gfx950 |
| [pull_request #4075](https://github.com/ROCm/aiter/pull/4075) | merged | available | Fix int32 overflow in batched_gemm_bf16 |
| [issue #4076](https://github.com/ROCm/aiter/issues/4076) | closed | discussion | Persistent MLA kernel (mla_decode_fwd work-stealing path) numerically wrong for multi-token prefill batches |
| [pull_request #4078](https://github.com/ROCm/aiter/pull/4078) | merged | available | [opus] backport #4056: gate TDM/named-barrier on clang>=22 for ROCm 7.0/7.1 (release/v0.1.17) |
| [pull_request #4082](https://github.com/ROCm/aiter/pull/4082) | merged | available | fix: synchronize custom collectives before return |
| [pull_request #4086](https://github.com/ROCm/aiter/pull/4086) | closed | available | Fix Gluon apis |
| [pull_request #4099](https://github.com/ROCm/aiter/pull/4099) | merged | available | fix: undeclared flag_color in TWOSHOT_DISPATCH_TP2_ONLY (breaks build after #3899) |
| [pull_request #4106](https://github.com/ROCm/aiter/pull/4106) | merged | available | [Bugfix] Fix py3.10 wheel build broken by pandas==3.0.3 pin (#4091) |
| [pull_request #4108](https://github.com/ROCm/aiter/pull/4108) | closed | available | Fix A8W4 CDNA4 scale addressing for padded MoE shapes |
| [pull_request #4117](https://github.com/ROCm/aiter/pull/4117) | merged | available | [MLA v4 nm] Ragged split_indptr short-seq fix + OOB/bucket tests |
| [issue #4126](https://github.com/ROCm/aiter/issues/4126) | open | discussion | [Bug] int32/i24 offset overflow in FMHA prefill ASM kernel for seqlen >= 8Mi |
| [pull_request #4131](https://github.com/ROCm/aiter/pull/4131) | merged | available | [Fix][dist] wrap per_group emit_bf16 fused AR+RMSNorm+quant in a torch.library op |
| [issue #4132](https://github.com/ROCm/aiter/issues/4132) | closed | discussion | [Issue]: Triton gemm_a8w8_blockscale compile failure for M=1, N=512, K=7168 |
| [pull_request #4133](https://github.com/ROCm/aiter/pull/4133) | closed | available | fix moe int8 fp4 oom rotation |
| [issue #4137](https://github.com/ROCm/aiter/issues/4137) | open | discussion | [Regression] Triton 3.7.0 causes ~4x regression in unified_attention on gfx950 |
| [pull_request #4141](https://github.com/ROCm/aiter/pull/4141) | closed | available | gemma4w4 split-k bug |
| [issue #4142](https://github.com/ROCm/aiter/issues/4142) | open | discussion | [Issue]: Crash with Qwen3.5 with tool calling enabled |
| [pull_request #4144](https://github.com/ROCm/aiter/pull/4144) | merged | available | [FIX] [MLA] Gate persistent MLA decode kernel by batch size |
| [pull_request #4155](https://github.com/ROCm/aiter/pull/4155) | merged | available | [gfx1250] fmha fwd bf16 hdim128/64 support per tensor bf16 for gfx1250: add sw workaround for setreg hw bug |
| [pull_request #4161](https://github.com/ROCm/aiter/pull/4161) | closed | available | [FlyDSL] Add strided-batched MXFP4/MXFP8 preshuffle batched GEMM (gfx950) |
| [pull_request #4162](https://github.com/ROCm/aiter/pull/4162) | closed | available | Fix gfx950 triton codegen crashes and numeric miscompiles on release_tmp3 |
| [pull_request #4163](https://github.com/ROCm/aiter/pull/4163) | merged | available | Fix gfx950 triton codegen crashes and numeric miscompiles on coming release |
| [pull_request #4171](https://github.com/ROCm/aiter/pull/4171) | merged | available | review-pr skill v2: dispatch gap rule, arch-string FP fix, P5 timing error, D10b FlyDSL |
| [pull_request #4172](https://github.com/ROCm/aiter/pull/4172) | merged | available | [CI] fix oom of moe ci |
| [issue #4174](https://github.com/ROCm/aiter/issues/4174) | closed | discussion | [Bug] custom_all_reduce.cu:397 hipIpcGetMemHandle fails when caller uses PYTORCH_HIP_ALLOC_CONF=expandable_segments:True |
| [pull_request #4175](https://github.com/ROCm/aiter/pull/4175) | closed | available | fix no ck compile |
| [issue #4176](https://github.com/ROCm/aiter/issues/4176) | closed | discussion | [Bug]  AITER `gemm_a4w4` MXFP4 f4gemm returns garbage when contraction dim K is not a multiple of 256 |
| [pull_request #4181](https://github.com/ROCm/aiter/pull/4181) | merged | available | [Triton/Gluon] Fix ragged-K mask in batched A16WFP4 GEMM |
| [pull_request #4194](https://github.com/ROCm/aiter/pull/4194) | merged | available | [Sglang+ATOM]Fix Qwen3.5 397B gfx942 tuned GEMM dispatch |
| [pull_request #4195](https://github.com/ROCm/aiter/pull/4195) | merged | available | fix(dsv4): floor fp8 e8m0 group amax to avoid zero-scale in fused qk … |
| [pull_request #4197](https://github.com/ROCm/aiter/pull/4197) | merged | available | Fix/gfx1250 flydsl jit |
| [pull_request #4201](https://github.com/ROCm/aiter/pull/4201) | merged | available | [Triton] [Gluon] [GFX12] pa_decode_sparse pa_prefill_sparse new async_gather API fix |
| [pull_request #4208](https://github.com/ROCm/aiter/pull/4208) | closed | available | fix: apply Black formatting to FlyDSL BMM W8A8 GFX1250 files |
| [pull_request #4214](https://github.com/ROCm/aiter/pull/4214) | closed | available | fix gfx12 ENABLE_Ck0 cmp err |
| [pull_request #4216](https://github.com/ROCm/aiter/pull/4216) | merged | available | [OPUS][ATOM] Update sparse prefill attn: fix rescale, zero padding scale and mask oob v |
| [pull_request #4220](https://github.com/ROCm/aiter/pull/4220) | merged | available | fix fused_qk_norm_rope_cache_quant build without ck |
| [pull_request #4224](https://github.com/ROCm/aiter/pull/4224) | merged | available | Repining CK to b6759456 and fixes for CI tests |
| [pull_request #4235](https://github.com/ROCm/aiter/pull/4235) | merged | available | fix FIPS crash in hash_signature |
| [pull_request #4237](https://github.com/ROCm/aiter/pull/4237) | merged | available | [Triton] [GFX950] BMM BF16 CI fix |
| [pull_request #4238](https://github.com/ROCm/aiter/pull/4238) | open | available | fix gemm a16w8/a8w8 scale regression |
| [pull_request #4240](https://github.com/ROCm/aiter/pull/4240) | closed | available | Make shuffle_scale_moe arch-agnostic  (Fix non-gfx950/gfx1250 regression) |
| [pull_request #4241](https://github.com/ROCm/aiter/pull/4241) | merged | available | [Triton] [Gluon] [GFX12] a8w8 blockscale gemm config avoid e2e hang |
| [pull_request #4244](https://github.com/ROCm/aiter/pull/4244) | merged | available | [triton][mqa] fix silent tail-row drop in deepgemm_fp8_paged_mqa_logits at large output stride |
| [pull_request #4245](https://github.com/ROCm/aiter/pull/4245) | merged | available | [MLA v4 nm] Fix NaN leak from OOB kv page-id folding to slot 0 |
| [pull_request #4247](https://github.com/ROCm/aiter/pull/4247) | merged | available | [bugfix] Topk gating nan/inf inputs |
| [pull_request #4252](https://github.com/ROCm/aiter/pull/4252) | closed | available | [FIX] Expert Map Parallel |
| [pull_request #4255](https://github.com/ROCm/aiter/pull/4255) | open | available | fix(triton): support paged MQA logits on gfx1201 |
| [pull_request #4273](https://github.com/ROCm/aiter/pull/4273) | closed | available | [FlyDSL] Add a strided-batched variant (BMM) of the A8W8 blockscale bpreshuffle GEMM for the gfx1250 |
| [pull_request #4277](https://github.com/ROCm/aiter/pull/4277) | closed | available | Dev/gugu fix |
| [pull_request #4282](https://github.com/ROCm/aiter/pull/4282) | merged | available | bug-fix + tuning of bf16 |
| [pull_request #4283](https://github.com/ROCm/aiter/pull/4283) | merged | available | [FlyDSL][AOT] Fix cktile_epilogue_silu AOT arg mismatch on release/v0.1.16.post4 |
| [issue #4289](https://github.com/ROCm/aiter/issues/4289) | open | discussion | SageAttention V quantization emits NaNs for all-zero channels |
| [issue #4290](https://github.com/ROCm/aiter/issues/4290) | open | discussion | Ragged paged-MQA logits use incorrect causal bounds for multi-token queries |
| [pull_request #4292](https://github.com/ROCm/aiter/pull/4292) | open | available | [Bugfix][Triton] Quantize zero SageAttention V channels without NaNs |
| [pull_request #4294](https://github.com/ROCm/aiter/pull/4294) | closed | available | [Bugfix] Fix IPC publication ordering in custom all-reduce |
| [pull_request #4296](https://github.com/ROCm/aiter/pull/4296) | merged | available | Fixing tag parsing syntax issue |
| [pull_request #4301](https://github.com/ROCm/aiter/pull/4301) | merged | available | [opus] fix(gfx942): retune stale GLM5 BF16 GEMM config |
| [issue #4304](https://github.com/ROCm/aiter/issues/4304) | open | discussion | [CI] aiter-release.yaml cannot build wheels for recent tags (post-v0.1.17 regression: start_aot needs GPU, torch 2.13 teardown bug, dispatch cannot pin torch) |
| [pull_request #4308](https://github.com/ROCm/aiter/pull/4308) | merged | available | Fix MLA non-persistent mode kernel return lse error |
| [pull_request #4312](https://github.com/ROCm/aiter/pull/4312) | merged | available | Enable stride aware indexing on top of strided blocks for block_size and heads (assumes contiguous head dim) of fused_qk_norm_rope_cache_pts_quant_shuffle() |
| [pull_request #4313](https://github.com/ROCm/aiter/pull/4313) | merged | available | Revert "Repining CK to b6759456 and fixes for CI tests" |
| [pull_request #4315](https://github.com/ROCm/aiter/pull/4315) | closed | available | [Fix][FlyDSL] Handle remainder workgroups in MoE XCD swizzle |
| [pull_request #4341](https://github.com/ROCm/aiter/pull/4341) | merged | available | fix(mla): refresh qh16 fp8 persistent decode HSACO for large page_id |
| [pull_request #4342](https://github.com/ROCm/aiter/pull/4342) | merged | available | Fix fused_qk_rope_concat_and_cache_mla for DCP |
| [pull_request #4343](https://github.com/ROCm/aiter/pull/4343) | merged | available | [FlyDSL] fix >4GB a4w4 weight buffer-offset overflow for pp8/pp4 kimi k2.6 |
| [pull_request #4346](https://github.com/ROCm/aiter/pull/4346) | merged | available | Fix: add missing end_sync barrier in fused allreduce+rmsnorm kernel |
| [issue #4350](https://github.com/ROCm/aiter/issues/4350) | open | discussion | mla_decode_fwd (ASM sparse-MLA decode) returns NaN nondeterministically with num_kv_splits=16 |
| [pull_request #4351](https://github.com/ROCm/aiter/pull/4351) | closed | available | fix(mla): refresh gfx950 MLA HSACO batch for large page_id |
| [issue #4356](https://github.com/ROCm/aiter/issues/4356) | open | discussion | [Feature]:  Make fused_qk_norm_rope_cache_pts_quant_shuffle stride-aware for packed KV cache |
| [pull_request #4365](https://github.com/ROCm/aiter/pull/4365) | open | available | [Bugfix][MLA] Gate gfx942 native qh64 fp8 decode to page_size=64 (fix page_size=1 GPU fault) |
| [pull_request #4375](https://github.com/ROCm/aiter/pull/4375) | merged | available | [Bug Fix]fix flyDSL MoE sorting graph capture break with dp attn + ep  |
| [pull_request #4378](https://github.com/ROCm/aiter/pull/4378) | open | available | [CI] [MLA] Deterministic single-split decode option for reproducible serving (fixes #4364) |
| [pull_request #4384](https://github.com/ROCm/aiter/pull/4384) | merged | available | Repining CK to f33252ce and fix build/test errors |
| [pull_request #4385](https://github.com/ROCm/aiter/pull/4385) | open | available | [Bugfix][Triton] Avoid RDNA4 unified attention LDS overflow |
| [pull_request #4389](https://github.com/ROCm/aiter/pull/4389) | closed | available | Fix AITER JIT builds on gfx90a |
| [pull_request #4397](https://github.com/ROCm/aiter/pull/4397) | merged | available | [Kimi-K3] FlyDSL SiTUv2 MoE kernels, strided grouped-topk, tuned configs |
| [pull_request #4406](https://github.com/ROCm/aiter/pull/4406) | merged | available | fix(gemm_a8w8_blockscale): prevent scale OOB and support Triton 3.6 |
| [pull_request #4416](https://github.com/ROCm/aiter/pull/4416) | closed | available | Fix large-token FlyDSL MoE launch and output limits |
| [pull_request #4417](https://github.com/ROCm/aiter/pull/4417) | merged | available | Fix large-token FlyDSL MoE launch and output limits |
| [pull_request #4420](https://github.com/ROCm/aiter/pull/4420) | closed | available | mla: guard NaN / empty splits in mla_reduce_v1 (persistent MLA split-KV decode) |
| [pull_request #4426](https://github.com/ROCm/aiter/pull/4426) | closed | available | Fix/gfx1250 a8w4 async gather api |
| [pull_request #4427](https://github.com/ROCm/aiter/pull/4427) | closed | available | [Bugfix][Triton] Fix large-stride KV address overflow in paged MQA logits |
| [pull_request #4429](https://github.com/ROCm/aiter/pull/4429) | merged | available | fix(flydsl-aot): map Situv2 activation in MoE AOT parse_csv |
| [pull_request #4432](https://github.com/ROCm/aiter/pull/4432) | closed | available | fix: use residual.stride(1) for MHC HC-slice indexing |
| [pull_request #4438](https://github.com/ROCm/aiter/pull/4438) | merged | available | fix(dsv4): use vec_size=32 for dim=1024 rotate-quant kernels |
| [pull_request #4449](https://github.com/ROCm/aiter/pull/4449) | merged | available | Fix for 32 bit GU offsets overflow |
| [pull_request #4452](https://github.com/ROCm/aiter/pull/4452) | merged | available | fix(mla): refresh gfx950 MLA HSACO for large page_id KV addressing |
| [pull_request #4462](https://github.com/ROCm/aiter/pull/4462) | open | available | [FMHA] Fix mha_varlen_fwd paged codegen branch |
| [pull_request #4463](https://github.com/ROCm/aiter/pull/4463) | merged | available | Add an opt-in a4w4 SiTUv2 MoE path and fix three SiTUv2 tuner defects |
| [pull_request #4467](https://github.com/ROCm/aiter/pull/4467) | merged | available | fix(module_rmsnorm_quant): bound packed FP4 output stores |
| [pull_request #4474](https://github.com/ROCm/aiter/pull/4474) | merged | available | [Bugfix][Triton] Fix int32 KV-offset overflow in _mla_gluon >2GB path |
| [pull_request #4482](https://github.com/ROCm/aiter/pull/4482) | merged | available | gfx1250: fix the grouped-MoE expert scan above 512 experts, and compute SiTUv2 instead of SiLU |
| [pull_request #4486](https://github.com/ROCm/aiter/pull/4486) | merged | available | [HIP] [CI] fix(cpp_itfs/pa): make the C++ paged_attention_ragged entry point usable, and test it |
| [pull_request #4488](https://github.com/ROCm/aiter/pull/4488) | closed | available | [Test] mla_gluon: regression test for the >2GB KV cache path |
| [pull_request #4494](https://github.com/ROCm/aiter/pull/4494) | merged | available | Fix ASM split-K semaphore deadlock under CUDA graph capture |
| [pull_request #4506](https://github.com/ROCm/aiter/pull/4506) | merged | available | [triton] fix transpose_scale in fused_rms_fp8_group_quant (was silently row-major) |
| [pull_request #4508](https://github.com/ROCm/aiter/pull/4508) | merged | available | [TRITON][GLUON] Fixing Python 3.14 Compatibility Issue About @aggregate  |
| [pull_request #4512](https://github.com/ROCm/aiter/pull/4512) | closed | available | fix(build): resolve gfx1100 targets across JIT paths |
| [pull_request #4516](https://github.com/ROCm/aiter/pull/4516) | merged | available | [CI] Fix SGLang downstream setup and enable DSV3.2 accuracy |
| [pull_request #4517](https://github.com/ROCm/aiter/pull/4517) | closed | available | [gfx950][Triton] Fix unified_attention num_stages > 1 crash with release_tmp3 |
| [pull_request #4519](https://github.com/ROCm/aiter/pull/4519) | open | available | [Triton] Fix gfx950 small-M AFP4WFP4 correctness |
| [issue #4528](https://github.com/ROCm/aiter/issues/4528) | open | discussion | [Issue]: [gfx950][fused MoE] Kimi-K3 A8W4 SiTUv2 token=8192 intermittently returns NaN |
| [pull_request #4529](https://github.com/ROCm/aiter/pull/4529) | merged | available | Fix LDS allocation for B-to-LDS FlyDSL Split-K HGEMM |
| [pull_request #4530](https://github.com/ROCm/aiter/pull/4530) | merged | available | [Triton MOE routing] Fix `memory access fault` surfacing in `0.1.16.post5` -> `0.1.19` update |
| [pull_request #4531](https://github.com/ROCm/aiter/pull/4531) | merged | available | [HIP] [kernel] mrope cache-quant: accept strided flash KV-cache view |
| [pull_request #4536](https://github.com/ROCm/aiter/pull/4536) | closed | available | [Bugfix][Kernel][Hardware][AMD] Fix invalid GFX12 architecture guard in AITER unified attention gluon reduce on gfx1201 |
| [pull_request #4537](https://github.com/ROCm/aiter/pull/4537) | closed | available | [gfx1250] Fix three gluon GEMM correctness bugs and tune the Kimi-K3 a16w16 shapes |
| [pull_request #4539](https://github.com/ROCm/aiter/pull/4539) | open | available | [HIP] Cache the paged_attention_v1 launch plan to fix batch=1 decode latency |
| [pull_request #4540](https://github.com/ROCm/aiter/pull/4540) | merged | available |     [FLYDSL] Fix GDR reductions for FlyDSL 0.2.4 |
| [pull_request #4543](https://github.com/ROCm/aiter/pull/4543) | merged | available | fix for mxmoe gemm2 |
| [pull_request #4545](https://github.com/ROCm/aiter/pull/4545) | merged | available | Fix Triton cache flooding in `_fwd_kernel_stage2_asm` (batch size as `constexpr`) |
| [pull_request #4546](https://github.com/ROCm/aiter/pull/4546) | merged | available | [fix][flydsl] fix oob scale descriptor in ptpc fp8 gemm |
| [pull_request #4547](https://github.com/ROCm/aiter/pull/4547) | merged | available | [Qwen3.5_dev] Cherry-pick fix for custom all-reduce |
| [pull_request #4548](https://github.com/ROCm/aiter/pull/4548) | merged | available | fix(flydsl): a16w4 follow-up — SEPARATED route regression, two silent-wrong guards, config test coverage |
| [pull_request #4550](https://github.com/ROCm/aiter/pull/4550) | closed | available | [FlyDSL] flydsl_gdr_decode: read strided q/k/v directly (qkv_contiguous=False) |
| [pull_request #4553](https://github.com/ROCm/aiter/pull/4553) | merged | available | fix mxmoe CI bug(flydsl0.2.4->0.3.0) |
| [pull_request #4561](https://github.com/ROCm/aiter/pull/4561) | merged | available | docs: fix ISA kernel optimization guide and example scripts |
| [pull_request #4566](https://github.com/ROCm/aiter/pull/4566) | open | available | fix(jit): isolate AITER extensions from HIP interposers |
| [pull_request #4567](https://github.com/ROCm/aiter/pull/4567) | merged | available | [Fix] Add assert for layernorm weight/input dtype mismatch |
| [pull_request #4573](https://github.com/ROCm/aiter/pull/4573) | merged | available | feat(flydsl): support strided GDN decode state routing |
| [pull_request #4579](https://github.com/ROCm/aiter/pull/4579) | merged | available | Removed block pointers in `lean_atten_paged.py` and fix large-KV indexing |
| [pull_request #4580](https://github.com/ROCm/aiter/pull/4580) | closed | available | [Bug] pa_mqa_logits: guard all OutLogits stores |
| [pull_request #4581](https://github.com/ROCm/aiter/pull/4581) | open | available | [Bug] Make blockscale split-K deterministic |
| [pull_request #4587](https://github.com/ROCm/aiter/pull/4587) | closed | available | [fix][mla] keep get_meta_param's split-offset table alive for captured CUDA graphs |
| [pull_request #4588](https://github.com/ROCm/aiter/pull/4588) | merged | available |  [fix][moe] Fix shuffle_scale_moe crashes with UnboundLocalError on gfx942 |
| [pull_request #4593](https://github.com/ROCm/aiter/pull/4593) | merged | available | fix(torch_guard): drop redundant aiter:: prefix from define schema for torch 2.13 |
| [pull_request #4605](https://github.com/ROCm/aiter/pull/4605) | merged | available | Fix reduce_scatter pynccl path |
| [pull_request #4608](https://github.com/ROCm/aiter/pull/4608) | merged | available | Carhuang/fix the rock compile |
| [pull_request #4612](https://github.com/ROCm/aiter/pull/4612) | open | available | [HIP] [CK] [BUG][MHA] Fix for MHA with softmax-sink |
| [pull_request #4621](https://github.com/ROCm/aiter/pull/4621) | merged | available | fix: car graph mode err when pytorch set expandable_segments:True |
| [pull_request #4623](https://github.com/ROCm/aiter/pull/4623) | merged | available | Fix profiler UnicodeDecodeError in aiter add/sigmoid op tests |
| [pull_request #4628](https://github.com/ROCm/aiter/pull/4628) | closed | available | fix(fused_moe): restore gfx942 FLAT kernel support |
| [issue #4633](https://github.com/ROCm/aiter/issues/4633) | open | discussion | [Bug] mhc_pre "CUDA error: invalid configuration argument" on MI300X (gfx942) during DeepSeek-V4-Flash-0731 profile_run |
| [issue #4634](https://github.com/ROCm/aiter/issues/4634) | open | discussion | [Bug] dsv4 a8w8_blockscale_bpreshuffle tuned CSV uses cu_num=80, never matches gfx942 nodes reporting cu_num=304 -> "This GEMM is not supported"; fixing the row surfaces a second bug in opus kernel-baking |
| [pull_request #4635](https://github.com/ROCm/aiter/pull/4635) | merged | available | [Bugfix] Fix the vector import for FlyDsl |
| [issue #4636](https://github.com/ROCm/aiter/issues/4636) | open | discussion | [Issue]: [Bug] `fused_moe` EP: illegal memory access for negative `topk_ids` (MXFP4 / per_1x32, gfx950) |
| [pull_request #4637](https://github.com/ROCm/aiter/pull/4637) | open | available | fix(quant): use saturating RNE for scaled int8 casts |
| [issue #4638](https://github.com/ROCm/aiter/issues/4638) | closed | discussion | [gfx950][MLA] FP8 qh16/q1 persistent sparse decode corrupts Stage-1 output nondeterministically |
| [pull_request #4639](https://github.com/ROCm/aiter/pull/4639) | merged | available | [Bugfix] Fix two build failures: hipify qualifier loss and std::min |
| [pull_request #4644](https://github.com/ROCm/aiter/pull/4644) | closed | available | [Gluon][MLA] Fix FP8 KV serving and vectorize split reduction |
| [pull_request #4660](https://github.com/ROCm/aiter/pull/4660) | merged | available | [fix](gpu): fix gpu arch detection |
| [issue #4667](https://github.com/ROCm/aiter/issues/4667) | closed | discussion | [GFX950][GLUON] Sparse-MLA decode path breaks generation accuracy under DP-attention (NaN in the KV cache, propagated not masked) |
| [pull_request #4671](https://github.com/ROCm/aiter/pull/4671) | merged | available | [Triton] Fix LDS OOM issue on MI300 |
| [pull_request #4673](https://github.com/ROCm/aiter/pull/4673) | merged | available | [triton] fix sparse decode gathering zeros from a strided cache |
| [pull_request #4675](https://github.com/ROCm/aiter/pull/4675) | merged | available | [fix][fmoe] propagate flat_mode through fmoe_g1u1 dispatch |
| [pull_request #4680](https://github.com/ROCm/aiter/pull/4680) | merged | available | fix(v4): stop turning row and block numbers into 32-bit addresses; add a direct-row SWA write |
| [pull_request #4682](https://github.com/ROCm/aiter/pull/4682) | merged | available | Fix causal fmha f8 hd256 kernel, return missing diagonal pairing |
| [pull_request #4685](https://github.com/ROCm/aiter/pull/4685) | merged | available | [Triton/Gluon] batched_gemm_a16wfp4: ragged-K regression test and operand shape validation |
| [pull_request #4687](https://github.com/ROCm/aiter/pull/4687) | merged | available | [Triton/Gluon] [gfx1250] fp8_mqa_logits: fix epilogue store masks for cu_start != 0 |
| [pull_request #4690](https://github.com/ROCm/aiter/pull/4690) | open | available | [triton][gemm] fused_fp4_bmm_rope: fix two OOB reads when EVEN_K is false |
| [pull_request #4691](https://github.com/ROCm/aiter/pull/4691) | closed | available | [Triton][GFX12] Fix Gluon API compatibility |
| [pull_request #4696](https://github.com/ROCm/aiter/pull/4696) | closed | available | Fix multi-rank JIT import race for on-demand modules |
| [issue #4701](https://github.com/ROCm/aiter/issues/4701) | open | discussion | [Feature][Bug]: a flydsl version mismatch takes down flash_attn_varlen_func on every arch` |
| [pull_request #4705](https://github.com/ROCm/aiter/pull/4705) | merged | available | Restore RNG seed in test_fused_rms_quant (fix flaky mxfp4 quant CI) |
| [pull_request #4707](https://github.com/ROCm/aiter/pull/4707) | merged | available | [FlyDSL] fix(flydsl): stabilize SiTUv2 AOT cache keys |
| [pull_request #4709](https://github.com/ROCm/aiter/pull/4709) | merged | available | Revert "Fix ASM split-K semaphore deadlock under CUDA graph capture" |
| [pull_request #4711](https://github.com/ROCm/aiter/pull/4711) | merged | available | Fix NaN in MLA Gluon MTP decode by zeroing fully causal-masked KV spl… |
| [pull_request #4716](https://github.com/ROCm/aiter/pull/4716) | closed | available | Skip CK batch-prefill paged-KV OOB fault cell (fp16/bf16, head_dim=128, page_size=16) |
| [pull_request #4722](https://github.com/ROCm/aiter/pull/4722) | merged | available | CI: publish per-case vLLM DI accuracy and enable Kimi |
| [pull_request #4725](https://github.com/ROCm/aiter/pull/4725) | merged | available | [fix] add missing <optional> header in topk_plain_kernels.cu |
| [pull_request #4731](https://github.com/ROCm/aiter/pull/4731) | closed | available | Fix fp8 mqa for dsv4 on gfx1250 |
| [issue #4735](https://github.com/ROCm/aiter/issues/4735) | open | discussion | [Bug]: gfx950 a16w16 bf16 tuned CSV hardcoded to cu_num=256, crashes serving when corrected (same pattern as #4634) |
| [pull_request #4740](https://github.com/ROCm/aiter/pull/4740) | open | available | [HIP] [JIT] Fix/gfx1201 bf16 g1u1 small m moe |
| [pull_request #4742](https://github.com/ROCm/aiter/pull/4742) | merged | available | fix(rope): tolerate missing original_max_position_embeddings |
| [issue #4743](https://github.com/ROCm/aiter/issues/4743) | open | discussion | gemm_a16w16_asm silently returns wrong results past 2**31 elements (32-bit buffer addressing) |
| [pull_request #4748](https://github.com/ROCm/aiter/pull/4748) | merged | available | [ASM] [HIP] [gfx1250] fix(asm gemm): add a_preshuffle=0 f4gemm & f8gemm, fix corner case support and enhance ut |
| [issue #4751](https://github.com/ROCm/aiter/issues/4751) | closed | discussion | [Bug] MLA persistent decode: bf16 query + fp8 KV aborts for gqa_ratio=16, max_seqlen_q > 4 |
| [issue #4752](https://github.com/ROCm/aiter/issues/4752) | open | discussion | [Bug] MLA persistent decode: bf16 query + fp8 KV aborts for gqa_ratio=16, max_seqlen_q > 4 |
| [pull_request #4753](https://github.com/ROCm/aiter/pull/4753) | merged | available | fix: LL proto ar dispatch |
| [issue #4770](https://github.com/ROCm/aiter/issues/4770) | open | discussion | [Bug] JIT-built module_fmha_fwd_bf16_opus rejects tensors from prebuilt module_aiter_core: pybind11 internals mismatch (v11 wheel vs v12 runtime JIT) |
| [pull_request #4774](https://github.com/ROCm/aiter/pull/4774) | merged | available | Fix 32-bit KV block offsets in gluon paged-MQA logits kernel (silent zero logits past 2 GiB) |
| [pull_request #4777](https://github.com/ROCm/aiter/pull/4777) | merged | available | fix(opus_gemm): use __align__ instead of alignas after __shared__ on … |
| [issue #4780](https://github.com/ROCm/aiter/issues/4780) | closed | discussion | [Bug] GroupNorm does not follow FP32 autocast policy |
| [pull_request #4786](https://github.com/ROCm/aiter/pull/4786) | closed | available | fix(custom_all_reduce): use SYSTEM scope + ACQUIRE ordering for cross-device signal loads |
| [issue #4788](https://github.com/ROCm/aiter/issues/4788) | closed | discussion | [Issue] [fused_moe] GLM-5.2-FP8 per_1x128 blockscale: tuned 1-stage config silently produces garbage (gsm8k=0) on gfx942; `AITER_BYPASS_TUNE_CONFIG=1` fixes it |
| [pull_request #4791](https://github.com/ROCm/aiter/pull/4791) | closed | available | fix(tuned_gemm): gate skinny GEMM default to archs with a real kernel |
| [pull_request #4797](https://github.com/ROCm/aiter/pull/4797) | closed | available | fix: generate CK FMHA kernels for gfx1250 |
| [issue #4799](https://github.com/ROCm/aiter/issues/4799) | closed | discussion | [Bug] Interrupted JIT codegen can leave and persistently reuse an incomplete CK MHA cache |
| [pull_request #4806](https://github.com/ROCm/aiter/pull/4806) | merged | available | [HIP] Fix and opt inverse rope group quant on gfx1250 |
| [pull_request #4809](https://github.com/ROCm/aiter/pull/4809) | closed | available | Fix lean attention for gfx950 |
| [pull_request #4811](https://github.com/ROCm/aiter/pull/4811) | merged | available | fix(fmoe): retune GLM-5 FP8 decode kernels |
| [pull_request #4812](https://github.com/ROCm/aiter/pull/4812) | open | available | Fix gfx1250 (NPS2, DPX mode) custom all-reduce input publication |
| [pull_request #4817](https://github.com/ROCm/aiter/pull/4817) | open | available | [HIP] fix: support torch.Stream in ctypes conversion |
| [pull_request #4818](https://github.com/ROCm/aiter/pull/4818) | closed | available | [Build][Bugfix] Prebuild fmha_fwd_bf16_opus to avoid JIT crash |
| [issue #4822](https://github.com/ROCm/aiter/issues/4822) | closed | discussion | [Issue][Bug][opus]: fmha_fwd_bf16_opus crashes during JIT (gfx950) |
| [pull_request #4825](https://github.com/ROCm/aiter/pull/4825) | merged | available | [Triton][DSV4] Fix non-stage1 paged MQA logits for KV block size > 1 |
| [issue #4827](https://github.com/ROCm/aiter/issues/4827) | closed | discussion | [Bug] MoeSortingMultiPhaseKernel_P0_v1: missing lower bound on signed expert id causes GPU memory fault under EP (one-line fix) |
| [pull_request #4829](https://github.com/ROCm/aiter/pull/4829) | merged | available | [CI] fix: lazily dequantize moe reference weights |
| [issue #4830](https://github.com/ROCm/aiter/issues/4830) | open | discussion | [Bug] `top_k_top_p_sampling_from_probs` segfaults (host-side) during vLLM sampler warm-up on MI300X (gfx942), aiter main @ e8f438a |
| [pull_request #4841](https://github.com/ROCm/aiter/pull/4841) | merged | available | [HIP] fix(topk): add acquire fence for mb radix barrier last block |
| [pull_request #4843](https://github.com/ROCm/aiter/pull/4843) | merged | available | [HIP] fix(sampling): support ROCm 10 by dropping hipcub::Traits dependency |
| [pull_request #4844](https://github.com/ROCm/aiter/pull/4844) | merged | available | fix moe ut oom |
| [pull_request #4847](https://github.com/ROCm/aiter/pull/4847) | merged | available | [HIP] [GFX950]Fix OPUS MHA TypeError Issue |
| [pull_request #4853](https://github.com/ROCm/aiter/pull/4853) | merged | available | [HIP] fix(topk_per_row): support ROCm 10 by dropping hipcub::Traits dependency |
| [issue #4855](https://github.com/ROCm/aiter/issues/4855) | closed | discussion | [Issue]: Silent wrong results on gfx942 TP8 with GLM-5.2-FP8: degenerate output, fixed by VLLM_ROCM_USE_AITER_CUSTOM_AR=0 |
| [pull_request #4856](https://github.com/ROCm/aiter/pull/4856) | closed | available | Fix Iris AllGather correctness and graph capture on gfx950 |
| [pull_request #4858](https://github.com/ROCm/aiter/pull/4858) | merged | available | [FlyDSL]fix deepseek v3 shape regression |
| [issue #4867](https://github.com/ROCm/aiter/issues/4867) | closed | discussion | [Triton] gemm_afp4wfp4 preshuffle split-K OOB (GPU memory fault) on gfx950 for M=32/N=8192/K=8192 (regressed by #4630) |
| [pull_request #4868](https://github.com/ROCm/aiter/pull/4868) | merged | available | [Triton/Gluon] [Bugfix] Guard RDNA unified attention against LDS overflow |
| [pull_request #4872](https://github.com/ROCm/aiter/pull/4872) | open | available | [HIP] fix(mla): fold fp8 qlen 2 onto the qseqlen-4 kernel on gfx950 |
| [pull_request #4880](https://github.com/ROCm/aiter/pull/4880) | open | available | [Triton/Gluon] fix pa_prefill perf regression for small HEAD_DIM |
| [pull_request #4883](https://github.com/ROCm/aiter/pull/4883) | merged | available | [Release v0.1.20] Cherry-pick ROCm 10 hipcub fixes |
| [issue #4888](https://github.com/ROCm/aiter/issues/4888) | open | discussion | [Bug][gfx942] 1-stage fused all-reduce + RMSNorm (custom_fused_ar_rms, use_1stage=True) is silently wrong on the first cold HIP-graph replay |
| [pull_request #4889](https://github.com/ROCm/aiter/pull/4889) | closed | available | [Triton] NUM_KSPLIT=1 for M<=32 preshuffled fp4 GEMM (N=8192, K=8192) (fixes #4867) |
| [pull_request #4911](https://github.com/ROCm/aiter/pull/4911) | merged | available | [FlyDSL] fix a4w4 moe prefill kernel |
| [pull_request #4915](https://github.com/ROCm/aiter/pull/4915) | open | available | [Config] [Kimi K3 fix] Drop gfx942/gfx950 opus rows from the BF16 tuned-GEMM tables |
| [pull_request #4916](https://github.com/ROCm/aiter/pull/4916) | merged | available | [Bugfix] Fix ASM split-K semaphore deadlock under CUDA graph capture |
| [issue #4921](https://github.com/ROCm/aiter/issues/4921) | closed | discussion | [Bug] raw_cached IPC pool is unusable: init_dist_env reads _pool['input'].tensor, which raises for plain-hipMalloc buffers |
| [pull_request #4923](https://github.com/ROCm/aiter/pull/4923) | open | available | [Docs] : fix MI300A gfx target in attention docs (gfx942, not gfx950) |
| [pull_request #4924](https://github.com/ROCm/aiter/pull/4924) | merged | available | fix(dist): make raw IPC input pools usable — remove init_dist_env's vestigial signal/buffer block, add explicit raw-pool override |
| [pull_request #4952](https://github.com/ROCm/aiter/pull/4952) | merged | available | [FlyDSL] fix(flydsl): stabilize GDN prepare triangular solve |
| [pull_request #4957](https://github.com/ROCm/aiter/pull/4957) | open | available | [MLA] Fix gfx942 gqa64 sparse-MLA decode GPU fault (route to capture-safe fold) |
| [pull_request #4959](https://github.com/ROCm/aiter/pull/4959) | merged | available | [CI] ci: fix Mori import smoke check quoting |
| [pull_request #4964](https://github.com/ROCm/aiter/pull/4964) | merged | available | [HIP] FIX MLA the nhead fold error for cp round robin |
| [pull_request #4965](https://github.com/ROCm/aiter/pull/4965) | merged | available | [HIP] topk_gating: fix dropped and out-of-range top-k slots |
| [pull_request #4974](https://github.com/ROCm/aiter/pull/4974) | merged | available | [HIP] Fix (custom_all_reduce): correct output RankData slot prediction during graph capture |
| [pull_request #4976](https://github.com/ROCm/aiter/pull/4976) | merged | available | fix(mha): select sink kernel when only sink_ptr is provided |
| [issue #4987](https://github.com/ROCm/aiter/issues/4987) | closed | discussion | # [gfx1250] FlyDSL MoE heuristic-fallback kernel fails to lower: `LLVM ERROR: Do not know how to expand this operator's operand!` (`raw.ptr.buffer.load.lds`) |
| [pull_request #4988](https://github.com/ROCm/aiter/pull/4988) | merged | available | [FlyDSL] [gfx1250] Fix compute-bound GEMM A scale TDM inner oob |
| [pull_request #4993](https://github.com/ROCm/aiter/pull/4993) | open | available | [Triton/Gluon] Fix PR#4562 and PR#4470 for GPT-OSS-120b on gfx1250 |
| [pull_request #4994](https://github.com/ROCm/aiter/pull/4994) | merged | available | [AMD][DSV4] Fix(fmoe): fuse stage-1 fp8 quant on the heuristic FlyDSL fallback |
| [pull_request #4995](https://github.com/ROCm/aiter/pull/4995) | merged | available | [ASM] fix(fmoe): add missing XQ scale barrier in a16 FP8-blockscale kernels |
| [pull_request #4998](https://github.com/ROCm/aiter/pull/4998) | open | available | [bugfix] Fix caching of dynamic FlyDSL stage2 tensors |
| [pull_request #4999](https://github.com/ROCm/aiter/pull/4999) | open | available | [Triton/Gluon] Fix AMDGCN codegen abort in fp8_mqa_logits past ~32K context |
| [pull_request #5006](https://github.com/ROCm/aiter/pull/5006) | merged | available | [Config] fix glm5 regression |
| [pull_request #5034](https://github.com/ROCm/aiter/pull/5034) | merged | available | [HIP] [Bugfix] Fix DSV4 FP4 KV-cache scattered row writes |
| [issue #5039](https://github.com/ROCm/aiter/issues/5039) | open | discussion | [Bug] top_k_top_p_sampling_from_probs(deterministic=True) segfaults on gfx942 with some builds; original race attribution withdrawn |
| [issue #5040](https://github.com/ROCm/aiter/issues/5040) | closed | discussion | [Bug][MLA] gfx942: native-support list claims (nhead=8, bf16, max_seqlen_q=2) but no such kernel is built — GPU fault instead of a clean error |
| [pull_request #5042](https://github.com/ROCm/aiter/pull/5042) | closed | available | [HIP] fix(topk): correct lambda arity in ob::radix_kernel / last_filter_kernel |
| [issue #5044](https://github.com/ROCm/aiter/issues/5044) | open | discussion | [Bug] HIP RMSNorm corrupts row-boundary elements for odd hidden sizes |
| [pull_request #5045](https://github.com/ROCm/aiter/pull/5045) | merged | available | [FlyDSL] Retune GLM5.2 mxfp4 MoE and fix a scale-view cache leak |
| [issue #5049](https://github.com/ROCm/aiter/issues/5049) | open | discussion | [Bug] fused MoE GPU-faults on GLM-5.3-Flash 288-expert/top-8 shape (gfx950, no tuned config) |
| [pull_request #5054](https://github.com/ROCm/aiter/pull/5054) | merged | available | perf(gfx1250): pin the sweeps that fault, put mori_ep back, fix three… |
| [pull_request #5063](https://github.com/ROCm/aiter/pull/5063) | closed | available | [Triton/Gluon] Fix BLOCK_M for large prefill with head_size >= 256 |
| [pull_request #5074](https://github.com/ROCm/aiter/pull/5074) | closed | available | perf(gfx1250): drop a16w16's 4 GiB pre-check, fail on wrong results |
| [pull_request #5079](https://github.com/ROCm/aiter/pull/5079) | closed | available | [Triton/Gluon] [CI] [DO NOT MERGE] ci: triton release_tmp2 + 3.8.0, with GDN block-ptr fix (#4950) |
| [pull_request #5083](https://github.com/ROCm/aiter/pull/5083) | closed | available | [Triton/Gluon] [CI] [DO NOT MERGE] ci: triton release_tmp2 + 3.8.0, with GDN block-ptr fix - no-e2e test |
| [issue #5086](https://github.com/ROCm/aiter/issues/5086) | open | discussion | [Bug] BF16 FMHA returns zero for finite extreme negative logits |
| [pull_request #5087](https://github.com/ROCm/aiter/pull/5087) | open | available | [HIP] [BugFix] Fix BF16 FMHA extreme negative logits |
| [issue #5091](https://github.com/ROCm/aiter/issues/5091) | open | discussion | [Bug] mp_tuner: a mapping error stalls the run forever — it is the only error path that never rebuilds gpu_map |
| [pull_request #5096](https://github.com/ROCm/aiter/pull/5096) | closed | available | [CK] Fix/ck2stages missing headers |
| [issue #5108](https://github.com/ROCm/aiter/issues/5108) | open | discussion | [Bug] GLM-5.3-Flash not run-to-run reproducible at temperature=0 on gfx950 above ~25k tokens — 15 causes eliminated, pattern matches #3261 / rocm-libraries#8639 |
| [pull_request #5127](https://github.com/ROCm/aiter/pull/5127) | open | available | Fix/opus jit catalog sync |
| [pull_request #5132](https://github.com/ROCm/aiter/pull/5132) | closed | available | [Triton/Gluon] [Fix] fix post-merge issues in dev-lumen cherry-pick (#4978) |
| [pull_request #5134](https://github.com/ROCm/aiter/pull/5134) | merged | available | [CI] Fix PR title tag workflow syntax |
| [pull_request #5135](https://github.com/ROCm/aiter/pull/5135) | closed | available | [CI] Fix missing brace in pr-title-tags label gate |
| [pull_request #5169](https://github.com/ROCm/aiter/pull/5169) | merged | available | [HIP] Fix topk_per_row compile on gfx1250 |
| [pull_request #5175](https://github.com/ROCm/aiter/pull/5175) | merged | available | [Triton/Gluon] fix triton 3.8 regression for rmsnorm, cap blocked BLOCK_SIZE, raise forward occupancy |
| [pull_request #5187](https://github.com/ROCm/aiter/pull/5187) | closed | available | Fix Black formatting in test_arch_resolution.py |
| [pull_request #5191](https://github.com/ROCm/aiter/pull/5191) | merged | available | [HIP] fix(sampling): drop unused out_idx workspace in topk_renorm_from_probs |
| [issue #5192](https://github.com/ROCm/aiter/issues/5192) | open | discussion | [Bug]: Memory access fault due to top_k_renorm_probs |
| [issue #5193](https://github.com/ROCm/aiter/issues/5193) | open | discussion | [Bug]: MLA get_meta_param returns an lru_cache'd device tensor, corrupting the split indptr under CUDA graph replay |
| [pull_request #5210](https://github.com/ROCm/aiter/pull/5210) | merged | available | Fix stale TopK availability checks |
| [pull_request #5211](https://github.com/ROCm/aiter/pull/5211) | open | available | [ASM] [HIP] fix(mla): mark bf16 mla_pfl prefill CSV/lookup as causal |
| [pull_request #5212](https://github.com/ROCm/aiter/pull/5212) | merged | available | [HIP] fix(mla/metadata): scale the auto KV-split count with the machine width |
| [pull_request #5220](https://github.com/ROCm/aiter/pull/5220) | open | available | [HIP] pa_sparse_prefill: address out with its own strides |
| [pull_request #5222](https://github.com/ROCm/aiter/pull/5222) | merged | available | [Release v0.1.21] Cherry-pick _fold_seqlen_indptr cudagraph-safe fix (#5202) |
| [pull_request #5225](https://github.com/ROCm/aiter/pull/5225) | closed | available | Fix dangling aiter.ops.flydsl.utils import breaking test collection |
| [pull_request #5227](https://github.com/ROCm/aiter/pull/5227) | merged | available | Revert "[AMD][DSV4] Fix(fmoe): fuse stage-1 fp8 quant on the heuristic FlyDSL fallback" |
| [issue #5229](https://github.com/ROCm/aiter/issues/5229) | open | discussion | [Issue]: gfx1201 (R9700) — Triton unified_attention overflows RDNA's LDS budget, and the ROCm 10.0 vLLM container ships no gfx1201 code objects |
| [issue #5233](https://github.com/ROCm/aiter/issues/5233) | open | discussion | MXFP4 MoE: CK-Tile stage-2 mis-indexes E8M0 scales when inter_dim % 256 != 0, returning silently wrong results |
| [pull_request #5261](https://github.com/ROCm/aiter/pull/5261) | merged | available | [Triton/Gluon] split K correct OOB afp4wfp4 |
| [pull_request #5269](https://github.com/ROCm/aiter/pull/5269) | open | available | [HIP] [OPUS] [CI] fix(jit): baton liveness is undecidable from pid+host under --network host |
| [pull_request #5270](https://github.com/ROCm/aiter/pull/5270) | closed | available | fix(tune): default batch size silently disables the tuner's own checkpointing |
| [pull_request #5271](https://github.com/ROCm/aiter/pull/5271) | merged | available | fix(mega_moe): stop the reference clamping SwiGLU at swiglu_limit=0 |
| [issue #5286](https://github.com/ROCm/aiter/issues/5286) | open | discussion | [Issue]: gemm_a8w8_blockscale (Triton) returns NaN when K/NUM_KSPLIT is not a multiple of BLOCK_SIZE_K (gfx1201 DEFAULT config, K=12800 -> vLLM garbage on R9700) |
| [pull_request #5290](https://github.com/ROCm/aiter/pull/5290) | open | available | [HIP] Fix rmsnorm_quant cross-row reads and writes for rows not a multiple of 4 bytes |
| [issue #5292](https://github.com/ROCm/aiter/issues/5292) | open | discussion | mhc_post silently computes wrong results when post_layer_mix / comb_res_mix are non-contiguous |
| [issue #5298](https://github.com/ROCm/aiter/issues/5298) | open | discussion | deepgemm_fp8_paged_mqa_logits crashes with SIGFPE for ChunkK=64 on gfx950 |
| [issue #5299](https://github.com/ROCm/aiter/issues/5299) | open | discussion | [Bug] AITER_FLYDSL_FORCE_REDUCE: comment states the inverse default, and the switch is inert on the tuned-config path |
| [pull_request #5307](https://github.com/ROCm/aiter/pull/5307) | closed | available | [FlyDSL][fix] (tuned_gemm): detach GEMM inputs before FlyDSL DLPack export |
| [pull_request #5314](https://github.com/ROCm/aiter/pull/5314) | merged | available | [Triton/Gluon] [HIP] Fix large tensor addressing-quant & inverse_rope |
| [pull_request #5318](https://github.com/ROCm/aiter/pull/5318) | merged | available | [CI] fix auditwheel excludes: versioned ROCm SONAMEs were grafting ~890MB into the wheel |
| [pull_request #5320](https://github.com/ROCm/aiter/pull/5320) | merged | available | [Triton/Gluon] Fix int32 overflow in _gluon_deepgemm_fp8_paged_mqa_logits_preshuffle_varctx K/scale load offset |
| [pull_request #5324](https://github.com/ROCm/aiter/pull/5324) | merged | available | [FlyDSL] fix(flydsl): zero GDR decode graph padding output |
| [pull_request #5327](https://github.com/ROCm/aiter/pull/5327) | merged | available | [FlyDSL] fix(flydsl): detach tensors before DLPack conversion |
| [pull_request #5329](https://github.com/ROCm/aiter/pull/5329) | merged | available | [HIP] [OPUS] fix: single-source opus's half-precision dtype spellings |
| [pull_request #5331](https://github.com/ROCm/aiter/pull/5331) | closed | available | [Triton/Gluon] Fix memory access fault in `batched_gemm_a16wfp4` for `K` not aligned with `BLOCK_SIZE_K` |
| [pull_request #5335](https://github.com/ROCm/aiter/pull/5335) | merged | available | [Triton/Gluon] [ASM] [HIP] MHA v4: fixes, refactor, new kernel, perf tweaks |
| [pull_request #5336](https://github.com/ROCm/aiter/pull/5336) | open | available | [HIP] [Bugfix] Fix gfx90a module_custom builds by guarding FP8 MFMA kernels |
| [pull_request #5346](https://github.com/ROCm/aiter/pull/5346) | merged | available | [FlyDSL] Megamoe restore 5001 aot fix |
| [issue #5351](https://github.com/ROCm/aiter/issues/5351) | closed | discussion | [Bug] Gluon MHA imports removed Triton utils module |
| [pull_request #5352](https://github.com/ROCm/aiter/pull/5352) | merged | available | [Triton/Gluon] [CI] [Bugfix] Fix stale MHA config-utils import |
| [pull_request #5364](https://github.com/ROCm/aiter/pull/5364) | merged | available | [FlyDSL] gfx950 fp8 FMHA: fix the all-masked-tile NaN |
| [pull_request #5365](https://github.com/ROCm/aiter/pull/5365) | merged | available | [CI] fix: fix the conflict of cpu isolation and sglang cpu affinity |
| [pull_request #5372](https://github.com/ROCm/aiter/pull/5372) | merged | available | [Triton/Gluon] Fix Triton backward autotune dimension keys |
| [pull_request #5385](https://github.com/ROCm/aiter/pull/5385) | merged | available | [CK] [Bugfix] ck_batched_gemm_bf16: derive operand strides from the tensors |
| [pull_request #5394](https://github.com/ROCm/aiter/pull/5394) | merged | available | [FlyDSL] Fix HSTU reference import fallback |
| [pull_request #5399](https://github.com/ROCm/aiter/pull/5399) | merged | available | [Triton/Gluon] [gfx950] Fix ff_a16w16_fused M<=8 launch failure, add tuned configs |
| [pull_request #5401](https://github.com/ROCm/aiter/pull/5401) | closed | available | [Triton/Gluon] fix(gluon): mask invalid V cache padding before PA accumulation |
| [issue #5418](https://github.com/ROCm/aiter/issues/5418) | closed | discussion | [Issue]: DeepSeek R1 MXFP4 core dumps due to compiler hazard after #5061 (0200ada1a) |
| [pull_request #5428](https://github.com/ROCm/aiter/pull/5428) | closed | available | [Triton] gemm_a16w16: replace the racy N=256,K=7168 M_LEQ_32 tile; guard tl.assume(stride_ck) |
| [pull_request #5438](https://github.com/ROCm/aiter/pull/5438) | merged | available | [FlyDSL] fix trunci AttributeError in qk_norm_rope TDM path |
| [pull_request #5441](https://github.com/ROCm/aiter/pull/5441) | merged | available | [FlyDSL] [gfx1201] Optimize causal Flash Attention and make V prefetch OOB-safe |
| [pull_request #5452](https://github.com/ROCm/aiter/pull/5452) | closed | available | [FlyDSL] [fix] fp8_mqa_logits: zero-extend the FN->FNUZ halves on gfx942 |
| [pull_request #5453](https://github.com/ROCm/aiter/pull/5453) | closed | available | [FlyDSL] [fix] fp8_mqa_logits: pass typed shift amounts to shrui |
| [pull_request #5463](https://github.com/ROCm/aiter/pull/5463) | merged | available | [Triton/Gluon] Fix test_mha_v3 AssertionError on Mismatched elements |
| [pull_request #5467](https://github.com/ROCm/aiter/pull/5467) | merged | available | [Fix] [Perf] Tune DSV4 EP48 stage2 for RCCL routing |
| [issue #5469](https://github.com/ROCm/aiter/issues/5469) | open | discussion | Crash for DeepSeek-V4-Flash TP+EP: fused_moe tuned-config lookup keys on local (per-rank) expert count under EP, never matches CSVs tuned for global expert count |
| [pull_request #5474](https://github.com/ROCm/aiter/pull/5474) | merged | available | [FlyDSL] Fix PA edge cases and add tuned page-128 support |
| [pull_request #5478](https://github.com/ROCm/aiter/pull/5478) | closed | available | [Triton/Gluon] [Attention] Add overflow-guarded per-call int32 varlen strides |
| [pull_request #5480](https://github.com/ROCm/aiter/pull/5480) | merged | available | [HIP] [Kernel] Fix group quant dispatch for hidden sizes in (4096, 6144] |
| [pull_request #5483](https://github.com/ROCm/aiter/pull/5483) | closed | available | [Triton/Gluon] [Config] fix(gfx1201): halve unified-attention attn_3d LDS by using one pipeline stage |
| [pull_request #5490](https://github.com/ROCm/aiter/pull/5490) | closed | available | [Triton/Gluon] [JIT] fix: resolve read-only tuning config failures and Python 3.10 JIT import errors |
| [pull_request #5501](https://github.com/ROCm/aiter/pull/5501) | merged | available | [Triton/Gluon] Fix gfx1250 Gluon MLA cache launch args |
| [issue #5502](https://github.com/ROCm/aiter/issues/5502) | open | discussion | [Bug] gfx942 CK SiLU MoE drops positive swiglu_limit in BF16/block-FP8 paths |
| [pull_request #5504](https://github.com/ROCm/aiter/pull/5504) | open | available | [FlyDSL] Fix the hardcoded die and CU counts in the FlyDSL kernels |
| [pull_request #5505](https://github.com/ROCm/aiter/pull/5505) | merged | available | [Triton/Gluon] Fix the hardcoded die and CU counts in the Triton kernels |
| [pull_request #5511](https://github.com/ROCm/aiter/pull/5511) | merged | available | [Triton/Gluon] EP Routing fix |
| [issue #5512](https://github.com/ROCm/aiter/issues/5512) | closed | discussion | [ROCm] GLM-5.3-Flash kpool indexer: GPU memory-access fault at max_num_batched_tokens=16384 (crash-loops production MI350 pods) |
| [pull_request #5518](https://github.com/ROCm/aiter/pull/5518) | merged | available | [FlyDSL] [gfx950] Add explicit page strides and 64-bit rebase for FP4 MQA logits |
| [pull_request #5519](https://github.com/ROCm/aiter/pull/5519) | merged | available | [FlyDSL] fix: select FMoE GEMM2 A addressing by stored buffer size |
| [pull_request #5526](https://github.com/ROCm/aiter/pull/5526) | merged | available | [FlyDSL] topk_select: half formats for k=1, routing re-fit, and a barrier the streaming selector was missing |
| [pull_request #5528](https://github.com/ROCm/aiter/pull/5528) | merged | available | [FlyDSL] fix bw formula |
| [pull_request #5535](https://github.com/ROCm/aiter/pull/5535) | closed | available | [ASM] [Fix] Scale gfx950 FP8 MLA softmax numerators before E4M3 |
| [issue #5550](https://github.com/ROCm/aiter/issues/5550) | closed | discussion | [Regression][gfx950][DSV4] e471f2c tuning CSV triggers corrupted low-batch generation |
| [pull_request #5558](https://github.com/ROCm/aiter/pull/5558) | merged | available | [Triton/Gluon] Fix MoE routing kernel compile failure |
| [pull_request #5559](https://github.com/ROCm/aiter/pull/5559) | open | available | [Bugfix][MLA] Fix reduce_partial_map over-allocation when max_split_per_batch is set |
| [pull_request #5561](https://github.com/ROCm/aiter/pull/5561) | open | available | [Bugfix] Drain FlyDSL stage-1 LDS-DMA loads before the tile barrier |
| [pull_request #5563](https://github.com/ROCm/aiter/pull/5563) | open | available | [JIT] Undefine __HIP_NO_HALF_{OPERATORS,CONVERSIONS}__ in COMMON_HIPCC_FLAGS (fix cold-JIT __half build failures on gfx942) |
| [pull_request #5569](https://github.com/ROCm/aiter/pull/5569) | closed | available | [CI] Satya/aiter reorg 2 fix import |
| [pull_request #5572](https://github.com/ROCm/aiter/pull/5572) | merged | available | [Triton/Gluon] fix: avoid Python 3.10 source inspection failures in MXFP4 JIT imports |
| [pull_request #5573](https://github.com/ROCm/aiter/pull/5573) | merged | available | fix(fused_moe): pad MXFP4 A4W4 MoE sort extent to a block_size multiple |
| [pull_request #5576](https://github.com/ROCm/aiter/pull/5576) | merged | available | [HIP] Fix a missing block_reduce barrier and rewrite indexer_qk_rope_quant_and_cache around the wave |
| [pull_request #5591](https://github.com/ROCm/aiter/pull/5591) | closed | available | test: repro for paged-MQA-logits Preshuffle=False OOB and score pollution |
| [pull_request #5594](https://github.com/ROCm/aiter/pull/5594) | closed | available | [Triton/Gluon] Fix flash_kda test in gfx942 |
| [issue #5595](https://github.com/ROCm/aiter/issues/5595) | closed | discussion | [ROCm][AITER]: get_2stage_cfgs: topk -= int(is_ep) incorrectly strips Fused Shared Expert column, producing wrong kernel config and gibberish output |
| [pull_request #5600](https://github.com/ROCm/aiter/pull/5600) | merged | available | [Triton/Gluon] fix(gluon): harden paged MQA logits prefetch masks (context_length + block-table capacity bounds) |
| [pull_request #5614](https://github.com/ROCm/aiter/pull/5614) | merged | available | [Triton/Gluon] [Bugfix] [Perf] Fix non-preshuffle MQA paging and large KV offsets, retune the decode grid, and cut plain-path instruction count |
| [pull_request #5624](https://github.com/ROCm/aiter/pull/5624) | merged | available | [Triton/Gluon] Accept strided leading dimensions in GDN L2Norm |
| [pull_request #5627](https://github.com/ROCm/aiter/pull/5627) | merged | available | [Triton/Gluon] Triton 3.6 FP8 MQA Logits gluon kernel fix |
| [pull_request #5629](https://github.com/ROCm/aiter/pull/5629) | merged | available | [Triton/Gluon] [CI] [GFX950] Fix mha_varlen_with_pe miscompile and optimize perf |
| [pull_request #5630](https://github.com/ROCm/aiter/pull/5630) | merged | available | [CK] fix(moe): handle 64-aligned A16W16 shards in CK dispatch |
| [pull_request #5638](https://github.com/ROCm/aiter/pull/5638) | merged | available | [Release v0.1.22] Cherry-pick MXFP4 MoE OOB fix, MoE sorting and routing fixes, fp8 MQA logits split-k and DSv4 tunings (#5573, #5295, #5558, #5603, #5627, #5485) |
| [issue #5643](https://github.com/ROCm/aiter/issues/5643) | closed | discussion | [Issue]: gemm_a8w8_blockscale: incorrect output when the output buffer exceeds 2 GiB and M is not tile-aligned |
| [issue #5644](https://github.com/ROCm/aiter/issues/5644) | closed | discussion | [Issue]: gemm_a8w8_blockscale: incorrect output when the output buffer reaches 4 GiB |
| [pull_request #5648](https://github.com/ROCm/aiter/pull/5648) | merged | available | [Triton/Gluon] [Bugfix][MLA] Mask the >2GB global_load path in mla_gluon decode (fixes gfx950 IMA) |
| [pull_request #5649](https://github.com/ROCm/aiter/pull/5649) | closed | available | [Triton/Gluon] [Config] gfx942: fix unified-attention prefill config for head_size >= 512 (Gemma-4 full-attention layers) |
| [pull_request #5654](https://github.com/ROCm/aiter/pull/5654) | open | available | [ASM] Fix gfx950 GQA16 FP8 paged attention short-tail NaNs |
| [pull_request #5655](https://github.com/ROCm/aiter/pull/5655) | merged | available | [FlyDSL] fix moe aux kernel ut |
| [issue #5661](https://github.com/ROCm/aiter/issues/5661) | closed | discussion | bench_unified_attention.py: fp8 KV -test reference is mis-scaled (false correctness failures) |
| [pull_request #5663](https://github.com/ROCm/aiter/pull/5663) | merged | available | [Triton/Gluon] Fix fp8 KV correctness reference in bench_unified_attention |
| [pull_request #5675](https://github.com/ROCm/aiter/pull/5675) | closed | available | [Triton] gfx942: fix head_size>=512 decode KV over-segmentation at low/mid batch |
| [issue #5679](https://github.com/ROCm/aiter/issues/5679) | open | discussion | gfx942: non-persistent MLA decode returns wrong output for bf16 nhead16 / qseqlen 8 (MTP verify) |
| [pull_request #5681](https://github.com/ROCm/aiter/pull/5681) | merged | available | fix(tuned_gemm): honour otype instead of casting a BF16 result to it |
| [pull_request #5687](https://github.com/ROCm/aiter/pull/5687) | merged | available | [Triton/Gluon] [CI] Fix Flash Attention CI failures |
| [pull_request #5692](https://github.com/ROCm/aiter/pull/5692) | open | available | [Triton/Gluon] [ASM] [HIP] Chefang/fix pa gqa16 short tail ps |
| [pull_request #5694](https://github.com/ROCm/aiter/pull/5694) | merged | available | [HIP] fix(custom_all_reduce): uniform trip count for the block barriers |
| [pull_request #5706](https://github.com/ROCm/aiter/pull/5706) | open | available | [tuning] Add DSv4 EP16 a4w4 fused-MoE tables + fix MXFP4 aux whitelist for EP shapes |
| [pull_request #5710](https://github.com/ROCm/aiter/pull/5710) | merged | available | [OPUS] fix(opus): prevent DSV4 DPA CI OOM with bounded route workspace buckets |
| [pull_request #5726](https://github.com/ROCm/aiter/pull/5726) | merged | available | [HIP] Fix grouped topk tie handling for GLM-5.2 accuracy |
| [pull_request #5734](https://github.com/ROCm/aiter/pull/5734) | merged | available | fused_moe: remove incorrect topk adjustment in get_2stage_cfgs for EP |
| [issue #5741](https://github.com/ROCm/aiter/issues/5741) | closed | discussion | [Defect]: Unified_attention produces wrong output using SPLIT_UNMASKED_LOOP=1 and SLIDING_WINDOW=1 |
| [pull_request #5746](https://github.com/ROCm/aiter/pull/5746) | merged | available | [ASM][gfx1250] refresh QH128 sparse-prefill and fix softmax mlog order |
| [pull_request #5747](https://github.com/ROCm/aiter/pull/5747) | open | available | [CK] Fix/moe ck2stages dim alignment |
| [pull_request #5749](https://github.com/ROCm/aiter/pull/5749) | merged | available | [Triton/Gluon] [Bugfix] [Perf] Support page size 8 in paged MQA logits on both layouts, and fix large KV offsets |
| [pull_request #5764](https://github.com/ROCm/aiter/pull/5764) | closed | available | WORKAROUND - fix a1_scale out-of-bounds read in fmoe_fp8_blockscale_g1u1 |
| [issue #5765](https://github.com/ROCm/aiter/issues/5765) | open | discussion | [Bug] bf16 MLA decode still wraps past a 4 GiB window from `ptr_KV` on gfx950 — qh16 / qh32 / qh128 (qh64 is fixed) |
| [issue #5769](https://github.com/ROCm/aiter/issues/5769) | open | discussion | [Bug] `fmoe_fp8_blockscale_g1u1` reads the activation scale past its end (per_1x128, gfx950) |
| [pull_request #5772](https://github.com/ROCm/aiter/pull/5772) | merged | available | [Triton/Gluon] [GFX950] Keep unified-attention block-table stride runtime |
| [pull_request #5775](https://github.com/ROCm/aiter/pull/5775) | merged | available | [Bug fix]Custom_all_reduce: send the real IPC offset instead of 0 |
| [issue #5781](https://github.com/ROCm/aiter/issues/5781) | open | discussion | [Issue]: bf16 GEMM asm kernels crash with GPU memory access fault on skinny M=1 shapes (gfx950) |
| [pull_request #5785](https://github.com/ROCm/aiter/pull/5785) | merged | available | [CI] review-pr: fix agent-timeout envelope so large-diff reviews do not spuriously time out |
| [pull_request #5790](https://github.com/ROCm/aiter/pull/5790) | merged | available | [Triton/Gluon] [Config] Tune gfx1201 unified attention 2d for D=512 for full attention and D=256 for Sliding Window (Gemma4 shapes) and fix D=1024 launches |
| [pull_request #5792](https://github.com/ROCm/aiter/pull/5792) | closed | available | Satya/integration/all triton test fixes |
| [pull_request #5793](https://github.com/ROCm/aiter/pull/5793) | open | available | [Triton/Gluon] [fix] Triton FA decode: bound K/V loads in non-paged split-K tail |
| [pull_request #5798](https://github.com/ROCm/aiter/pull/5798) | merged | available | [Triton/Gluon] [ASM] [HIP] Mha v4: adds bf16 sparse, LSE support, KV varlen, fixes, etc |
| [pull_request #5800](https://github.com/ROCm/aiter/pull/5800) | merged | available | [Triton/Gluon] fix gluon import and benchmark + tune fused_clamp_act_mul for gfx950 |
| [pull_request #5801](https://github.com/ROCm/aiter/pull/5801) | open | available | [FlyDSL] Fix gfx1250 TDM grouped GEMM bias index missing in calculation |
| [pull_request #5804](https://github.com/ROCm/aiter/pull/5804) | merged | available | [FlyDSL] fix(flydsl): support kmk3 ep moe & opt for ep moe gemm2 |
| [pull_request #5813](https://github.com/ROCm/aiter/pull/5813) | merged | available | fix: custom_all_reduce ci hang |
| [issue #5826](https://github.com/ROCm/aiter/issues/5826) | closed | discussion | [Issue]: bf16 MLA decode on gfx942 reads the wrong KV past 4 GiB from ptr_KV |
| [pull_request #5831](https://github.com/ROCm/aiter/pull/5831) | closed | available | [Triton/Gluon] [fix] moe_gemm_mxfp8: zero-init output, graph-safe routing, skip redundant copy |
| [pull_request #5837](https://github.com/ROCm/aiter/pull/5837) | merged | available | fix: ci comm kernel ut hang |
| [pull_request #5838](https://github.com/ROCm/aiter/pull/5838) | merged | available | fix mega ubench |
| [pull_request #5848](https://github.com/ROCm/aiter/pull/5848) | open | available | [HIP] [OPUS] [JIT] Fix the hardcoded die and CU counts in the opus kernels |
| [pull_request #5849](https://github.com/ROCm/aiter/pull/5849) | open | available | [Tuning] A family-agnostic race for large candidate fields (draft, not for review yet) |
| [pull_request #5860](https://github.com/ROCm/aiter/pull/5860) | merged | available | [Triton/Gluon] [Bugfix][MLA] Follow-up: fix stale comments + test hardening (#5648) |
| [pull_request #5883](https://github.com/ROCm/aiter/pull/5883) | open | available | Ci timeout fix recon |
| [pull_request #5886](https://github.com/ROCm/aiter/pull/5886) | merged | available | [Triton/Gluon] Fix pa_decode compile error with newer Triton: don't index scalar alpha |
| [issue #5888](https://github.com/ROCm/aiter/issues/5888) | open | discussion | [Bug] moe_gemm_a16w4 gfx950 Gluon backend AttributeError: get_scaled_upcast_fp4_scale_layout missing (v0.1.23 regression, #5355) |
| [pull_request #5893](https://github.com/ROCm/aiter/pull/5893) | open | available | [HIP] fix(mla): stop gfx950 MLA decode from reading wrong KV past 4 GiB |
| [issue #5894](https://github.com/ROCm/aiter/issues/5894) | open | discussion | [Bug] [fa]gfx950 hd128 causal bwd kernels write dK = 0 under GPU sharing (missing s_barrier) |
| [pull_request #5905](https://github.com/ROCm/aiter/pull/5905) | merged | available | [MLA v4 nm] Test fix _run_one_point reading packed BF16 as FP32 partials |
| [pull_request #5909](https://github.com/ROCm/aiter/pull/5909) | merged | available | [Triton/Gluon] Gluon PA decode: fix VGPR blow-up on Triton 3.8 |
| [pull_request #5910](https://github.com/ROCm/aiter/pull/5910) | open | available | [fix] Make dropout-free varlen attention inference CUDA-graph capturable |
| [pull_request #5911](https://github.com/ROCm/aiter/pull/5911) | closed | available | [HIP] fix(quant): remove duplicate hip_bfloat16 template specialization in quant_mxfp6_gemm.cu |
| [pull_request #5915](https://github.com/ROCm/aiter/pull/5915) | merged | available | [Triton/Gluon] Gluon PA decode: fix causal mask across splits |
| [pull_request #5936](https://github.com/ROCm/aiter/pull/5936) | merged | available | [HIP] fix: remove stale MXFP4 MoE aux generated sources |
| [pull_request #5938](https://github.com/ROCm/aiter/pull/5938) | merged | available | [JIT] fix(jit): keep detached-head advice local to third-party clone |
| [pull_request #5948](https://github.com/ROCm/aiter/pull/5948) | merged | available | [HIP] Fix 3D binary-op broadcast guard for incompatible shapes |
| [issue #5951](https://github.com/ROCm/aiter/issues/5951) | open | discussion | gdr_decode_packed_bf16 accepts NaN fixed scale and returns NaN output |
| [issue #5954](https://github.com/ROCm/aiter/issues/5954) | open | discussion | [Bug] gfx950 OPUS persistent BF16 kid 300 output depends on partial-K row padding |
| [pull_request #5963](https://github.com/ROCm/aiter/pull/5963) | merged | available | [Triton/Gluon] [GFX950] Fix LDS OOM on mxfp8 triton gemm |
| [pull_request #5964](https://github.com/ROCm/aiter/pull/5964) | merged | available | [Triton/Gluon] [Config] Fix docs and remove Kpack from 1250 configs |
| [pull_request #5971](https://github.com/ROCm/aiter/pull/5971) | closed | available | [JIT] fix(jit): fail fast and retry third-party clone failures |
| [pull_request #5977](https://github.com/ROCm/aiter/pull/5977) | merged | available | [ASM] [HIP] [gfx1250] asm mha bf16 hd192x128: strided q/k/v/out |
| [pull_request #5983](https://github.com/ROCm/aiter/pull/5983) | open | available | [Triton/Gluon] [Config] Fix gfx950 FP8 preshuffle shared-memory overflow |
| [pull_request #5984](https://github.com/ROCm/aiter/pull/5984) | merged | available | [Triton/Gluon] Fix Conv3D CPU tests with a CUDA default device |
| [pull_request #5989](https://github.com/ROCm/aiter/pull/5989) | merged | available | [CI] [JIT] Fix ATOM GPU isolation and startup failures |
| [issue #5990](https://github.com/ROCm/aiter/issues/5990) | closed | discussion | [gfx950][Triton/Gluon] Unified attention: scf.for i64/i32 loop-carried type mismatch breaks CUDA-graph capture |
| [pull_request #5991](https://github.com/ROCm/aiter/pull/5991) | merged | available | [Bugfix] Fix missing extension module names in pretune builds |
| [pull_request #6002](https://github.com/ROCm/aiter/pull/6002) | merged | available | [Triton/Gluon] [CI] [gfx942] Tuned sparse MLA prefill for DSv4.1-Flash TP4; fix attn_sink in Triton fallback |
| [pull_request #6009](https://github.com/ROCm/aiter/pull/6009) | merged | available | [Triton/Gluon] Unified attention sglang compatability fix |
| [pull_request #6013](https://github.com/ROCm/aiter/pull/6013) | open | available | [CK] [CI] [Bugfix] Fix gfx942 FLAT candidates in ASM FMoE tuning |
| [pull_request #6018](https://github.com/ROCm/aiter/pull/6018) | closed | available | [Triton/Gluon] [Perf] Fix dynamic_mxfp4_quant launch grid for decode-sized M |
| [pull_request #6022](https://github.com/ROCm/aiter/pull/6022) | open | available | [CK] [bug fix] Fix wrong cktile 2stages `moe_gemm1_heuristic_dispatcher` dispatch in case a template is not built, add template specialization for `(Swiglu, HasBias=false, split_k=1)` |
| [pull_request #6054](https://github.com/ROCm/aiter/pull/6054) | open | available | fix: diverge on active chunks in topk decode |
| [pull_request #6063](https://github.com/ROCm/aiter/pull/6063) | closed | available | [Triton/Gluon] Fix Triton Conv2D/Conv3D caching for inference tensor weights |
| [pull_request #6071](https://github.com/ROCm/aiter/pull/6071) | merged | available | [Triton/Gluon] [Bench] Fix bench_moe_gemm_int8_smoothquant and bench_moe_gemm_a8w8_blockscale |
| [issue #6072](https://github.com/ROCm/aiter/issues/6072) | open | discussion | [Bug] moe_gemm_a16w4 gfx950 Gluon kernel fails to compile when indices are upcast to int64 (buffer_load_to_shared needs int32 offsets) |
| [pull_request #6080](https://github.com/ROCm/aiter/pull/6080) | merged | available | fix topk_select restriction |
| [pull_request #6081](https://github.com/ROCm/aiter/pull/6081) | open | available | [Triton/Gluon] Fix: gfx1250 unified attention faults and NaNs |
| [pull_request #6082](https://github.com/ROCm/aiter/pull/6082) | merged | available | [Triton/Gluon] [Bugfix] batched_gemm_a8w8: keep scale loads in bounds |
| [pull_request #6086](https://github.com/ROCm/aiter/pull/6086) | open | available | [cktile BF16-MXFP4 MOE][bug] Fix wrong output with `model_dim` not multiple of 512 with swiglu + separated gate/up |
| [pull_request #6091](https://github.com/ROCm/aiter/pull/6091) | open | available | [HIP] [MLA] Fix non-uniform query offsets after head folding |
| [pull_request #6092](https://github.com/ROCm/aiter/pull/6092) | merged | available | [Triton/Gluon] Fix Triton Conv2D/Conv3D caching for inference tensor weights |
| [issue #6093](https://github.com/ROCm/aiter/issues/6093) | closed | discussion | [Issue]: Triton topk returns repeated / out-of-range indices and NaN for rows containing -inf |
| [pull_request #6095](https://github.com/ROCm/aiter/pull/6095) | merged | available | [Triton/Gluon] [Bugfix] Fix Triton topk for rows containing -inf |
| [pull_request #6113](https://github.com/ROCm/aiter/pull/6113) | open | available | [FlyDSL] Fix force-reduce Stage-2 dispatch |
| [pull_request #6120](https://github.com/ROCm/aiter/pull/6120) | closed | available | [Triton/Gluon] [MLA] Fix fused gather_kv_b_proj on gfx1250 |
| [pull_request #6127](https://github.com/ROCm/aiter/pull/6127) | merged | available | [FlyDSL] MegaMoEV2: decode/prefill optimizations and Stage1 LDS broadcast race fix |
| [pull_request #6129](https://github.com/ROCm/aiter/pull/6129) | merged | available | fix(custom_all_reduce): allocate IPC handle tensors on the host |
| [issue #6137](https://github.com/ROCm/aiter/issues/6137) | open | discussion | [Bug] gfx942: v3 FP8 FMHA and Triton Sage drop softmax mass (constant-V output ≈ 0.42) |
| [pull_request #6166](https://github.com/ROCm/aiter/pull/6166) | merged | available | [HIP] Fix indexer_k_quant_and_cache launching a kernel the wave32 code object does not define |
| [pull_request #6170](https://github.com/ROCm/aiter/pull/6170) | open | available | [FlyDSL] [MoE] Fix a race in the async stage-1 LDS pipeline; add AITER_MOE_SKIP_INTER_PAD |
| [pull_request #6178](https://github.com/ROCm/aiter/pull/6178) | merged | available | [CK] Repin CK submodule to fetchable develop commit (relu2/half_t fix) |
| [pull_request #6180](https://github.com/ROCm/aiter/pull/6180) | open | available | [Triton/Gluon] MHA: write -inf LSE for fully masked rows, not 0.0 |
| [pull_request #6181](https://github.com/ROCm/aiter/pull/6181) | merged | available | [Triton/Gluon] Fix MXFP4 and MXFP8 fallback for older Triton |
| [pull_request #6188](https://github.com/ROCm/aiter/pull/6188) | open | available | [HIP] Fix out-of-bounds read in MLA metadata planner when head-folding |
| [pull_request #6197](https://github.com/ROCm/aiter/pull/6197) | closed | available | [Triton/Gluon] Fix arch_info import without a GPU |
| [pull_request #6198](https://github.com/ROCm/aiter/pull/6198) | merged | available | [HIP] [Fix] mla_decode_stage1_asm_fwd: reject MLA rows that are not 576 wide |
| [pull_request #6203](https://github.com/ROCm/aiter/pull/6203) | closed | available | [Build] fix: Skip kernel prebuild during package metadata generation |
| [pull_request #6204](https://github.com/ROCm/aiter/pull/6204) | closed | available | [JIT] fix: Use live HIP device properties when rocminfo returns no architecture |
| [pull_request #6207](https://github.com/ROCm/aiter/pull/6207) | closed | available | [JIT] fix: Accept generic torch.Stream objects in native launch argument conversion |
| [pull_request #6209](https://github.com/ROCm/aiter/pull/6209) | closed | available | [FlyDSL] perf: Support Kimi-K3 MXFP4 MoE tiles, strided inputs, and SiTUv2 |
| [pull_request #6215](https://github.com/ROCm/aiter/pull/6215) | closed | available | [Triton/Gluon] fix: Guard fused MLA query RoPE and allow independent FP8 query scaling |
| [issue #6222](https://github.com/ROCm/aiter/issues/6222) | closed | discussion | [Issue]: `sage_quant` / `fav3_sage_wrapper_func`: wrong results and out-of-bounds writes for non-dense Q/K/V |
| [pull_request #6223](https://github.com/ROCm/aiter/pull/6223) | merged | available | [ASM] [Bugfix] Fix gfx942 BF16 MLA KV addressing beyond 4 GiB |
| [pull_request #6237](https://github.com/ROCm/aiter/pull/6237) | open | available | [CK] Catch MoE accuracy failures that CI currently logs and passes: per-file strict checkAllclose and per-row tuner scoring |
| [pull_request #6260](https://github.com/ROCm/aiter/pull/6260) | open | available | [OPUS] [FlyDSL] [JIT] [Bugfix] Fix metadata-only setup.py and empty rocminfo handling |
| [issue #6275](https://github.com/ROCm/aiter/issues/6275) | open | discussion | [Bug] fused_moe dynamic per-tensor quant: inf in an unrouted/padding row corrupts the entire batch's output |
| [pull_request #6277](https://github.com/ROCm/aiter/pull/6277) | open | available | [ASM] [HIP] [CI] [MLA] [Bugfix] Fix and optimize the gfx942 MLA decode/prefill kernels |
| [pull_request #6295](https://github.com/ROCm/aiter/pull/6295) | open | available | fix(fused_moe): rank get_block_size_M candidates by useful work, not rounds of tiles |
| [pull_request #6304](https://github.com/ROCm/aiter/pull/6304) | merged | available | [CI] Fix Bandit high findings |
| [issue #6315](https://github.com/ROCm/aiter/issues/6315) | closed | discussion | [Issue]: fused_rearrange_sigmoid_gated_delta_rule with is_kda=True reads the wrong gate for tokens after the first |
| [issue #6319](https://github.com/ROCm/aiter/issues/6319) | closed | discussion | [Issue]: Triton paged_attention_decode returns wrong output for non-power-of-two KV block sizes |
| [pull_request #6321](https://github.com/ROCm/aiter/pull/6321) | merged | available | [Triton/Gluon] [Bugfix] Advance KDA gate pointer by the token stride in fused_rearrange_sigmoid_gdr |
| [pull_request #6327](https://github.com/ROCm/aiter/pull/6327) | merged | available | [Triton/Gluon] [JIT] [Bugfix] add support for MI300A and fix XCD count |
| [pull_request #6339](https://github.com/ROCm/aiter/pull/6339) | closed | available | [Triton/Gluon] Fix unified attention routing for speculative decode |
| [issue #6341](https://github.com/ROCm/aiter/issues/6341) | open | discussion | [Bug] _as_int crashes on float strings in tuned_grouped_fmoe.csv |
| [pull_request #6342](https://github.com/ROCm/aiter/pull/6342) | open | available | [FlyDSL] fix: handle float strings in _as_int for CSV config parsing |
| [issue #6344](https://github.com/ROCm/aiter/issues/6344) | closed | discussion | [gfx1250] RMSNorm returns wrong values: row tails are not written when N % 8 != 0, and wide rows sometimes get a wrong scale |
| [pull_request #6356](https://github.com/ROCm/aiter/pull/6356) | open | available | [CK] [Bugfix] Fix gfx1250 grouped MoE tuning and re-tune 18 A8W4 and A4W4 rows |
| [pull_request #6366](https://github.com/ROCm/aiter/pull/6366) | closed | available | [Triton/Gluon] [HIP] [CK] review-pr: add HK20 (submodule upstream check) and A4 (new-feature regression guard) |
| [pull_request #6368](https://github.com/ROCm/aiter/pull/6368) | merged | available | [FlyDSL] [gfx950] Fix 8-wave a8w8 GEMM reading LDS before the last tile lands |
| [pull_request #6392](https://github.com/ROCm/aiter/pull/6392) | merged | available | [fix] Key GLM-5 MXFP4 EP4 fused-MoE rows on topk 9 and add prefill rows |
| [pull_request #6400](https://github.com/ROCm/aiter/pull/6400) | merged | available | [Triton/Gluon] sage_quant: use each tensor's own strides for Q/K/V inputs and outputs |
| [pull_request #6401](https://github.com/ROCm/aiter/pull/6401) | open | available | [Triton/Gluon] [Bugfix] Fix the fused_atomic Triton flash attention backward |
| [pull_request #6406](https://github.com/ROCm/aiter/pull/6406) | merged | available | [CI][Triton/Gluon] Fix pa_prefill default device leak |
| [issue #6413](https://github.com/ROCm/aiter/issues/6413) | open | discussion | [mha_v4] Suspected correctness issue: sorted-sparse output differs from dense for the MXFP8 recipe with an all-true block mask (gfx950) |
| [issue #6414](https://github.com/ROCm/aiter/issues/6414) | open | discussion | [mha_v4] Suspected correctness issue: MXFP6 / MXFP4 V recipes are wrong when the KV length is not a multiple of 128 (gfx950) |
| [pull_request #6422](https://github.com/ROCm/aiter/pull/6422) | merged | available | [ASM] fix(mla): prevent gfx950 FP8 softmax underflow |
| [pull_request #6425](https://github.com/ROCm/aiter/pull/6425) | merged | available | [FlyDSL] fix megamoe ubench |
| [pull_request #6428](https://github.com/ROCm/aiter/pull/6428) | merged | available | [Triton/Gluon] Fix NaN dq in Triton MHA backward when every logit of a row is very n… |
| [pull_request #6446](https://github.com/ROCm/aiter/pull/6446) | merged | available | [HIP] Fix ar_ll128_unroll2 hang on consecutive calls of different sizes |
| [pull_request #6456](https://github.com/ROCm/aiter/pull/6456) | merged | available | fix: zero-pad XQ to padded weight K for all a8w8 bpreshuffle backends |
| [pull_request #6466](https://github.com/ROCm/aiter/pull/6466) | merged | available | [CI] Report Windows smoke test accuracy diffs |
| [pull_request #6467](https://github.com/ROCm/aiter/pull/6467) | merged | available | [HIP] [BUG fix] Initialize reverse route indices before Opus sorting |
| [pull_request #6471](https://github.com/ROCm/aiter/pull/6471) | merged | available | [Fix] topk_per_row_argmax: return early on zero rows |
| [pull_request #6475](https://github.com/ROCm/aiter/pull/6475) | open | available | [Triton/Gluon] [Bugfix] unified_attention: mask the V page tail past seqused_k (NaN/Inf leak) |
| [pull_request #6478](https://github.com/ROCm/aiter/pull/6478) | merged | available | [HIP] [CK] [MoE] Fix missing SwiGLU non-split no-bias CK-Tile MXFP4 dispatch (follow-up to #6376 revert) |
| [pull_request #6481](https://github.com/ROCm/aiter/pull/6481) | merged | available | [ASM] [Bugfix] Fix gfx950 MLA KV addressing and optimize gfx942 addressing |
| [pull_request #6486](https://github.com/ROCm/aiter/pull/6486) | open | available | [HIP] [Bugfix] Fix Gluon PA AOT padding specialization and cache reuse |
| [pull_request #6491](https://github.com/ROCm/aiter/pull/6491) | merged | available | [Triton/Gluon] Fix shuffled kv cache usage for mla prefill bench |
| [pull_request #6493](https://github.com/ROCm/aiter/pull/6493) | merged | available | [Triton/Gluon] Fix HSTU test dtype failures |
| [issue #6497](https://github.com/ROCm/aiter/issues/6497) | closed | discussion | Fix copilot reviews being too verbose. |
| [pull_request #6511](https://github.com/ROCm/aiter/pull/6511) | open | available | [CK] [FlyDSL] fix(fused_moe): make the MXFP4 MoE stage2 epilogue deterministic by default |
| [pull_request #6519](https://github.com/ROCm/aiter/pull/6519) | merged | available | [HIP] fix(moe): bound scatter-reduce staging reads |
| [pull_request #6524](https://github.com/ROCm/aiter/pull/6524) | open | available | [HIP] [MLA][gfx942] Fix BF16 decode dispatch for GQA 64 |
| [pull_request #6528](https://github.com/ROCm/aiter/pull/6528) | merged | available | [ASM] fix(pa): correct gfx950 page16 short-tail entry guards |
| [pull_request #6539](https://github.com/ROCm/aiter/pull/6539) | closed | available | [FlyDSL] Fix cross-wave LDS race on the last K tile in 8-wave GEMM and gather_kv_b_proj |
| [pull_request #6541](https://github.com/ROCm/aiter/pull/6541) | merged | available | [FlyDSL] fix(comm-fused-moe): key winners by GPU model |
| [pull_request #6556](https://github.com/ROCm/aiter/pull/6556) | merged | available | [FlyDSL] [MegaMoE] fix(dispatch): source-indexed payload for every rank at the indexed MTPR class |
| [issue #6565](https://github.com/ROCm/aiter/issues/6565) | open | discussion | [Issue]: a8w4 fused_moe writes NaN at small token counts on gfx950 (uninitialized padded scratch) |
| [pull_request #6566](https://github.com/ROCm/aiter/pull/6566) | closed | available | fix(attention): zero empty decode rows in unified attention |
| [pull_request #6568](https://github.com/ROCm/aiter/pull/6568) | closed | available | [FlyDSL] [Bugfix] Initialize padded MoE scratch to stop NaN at small token counts (gfx950 a8w4) |
| [pull_request #6569](https://github.com/ROCm/aiter/pull/6569) | merged | available | [ASM] [Bugfix] Fix gfx942 PA KV tail handling for lengths 241-255 |
| [pull_request #6578](https://github.com/ROCm/aiter/pull/6578) | merged | available | [ASM] Fix KV addressing, mask scratch and empty splits in gfx950 BF16 32-head MLA |
| [pull_request #6579](https://github.com/ROCm/aiter/pull/6579) | open | available | [JIT] Fix an indefinite JIT build hang when a lock holder is a zombie |
| [pull_request #6581](https://github.com/ROCm/aiter/pull/6581) | merged | available | [Triton/Gluon] fix(attention): normalize Gluon split constexpr values |
| [pull_request #6584](https://github.com/ROCm/aiter/pull/6584) | closed | available | [HIP] Add q_head_stride to the fused QK-norm + MRoPE + KV-cache kernel |
| [pull_request #6586](https://github.com/ROCm/aiter/pull/6586) | open | available | [HIP] [Fix][Perf] topk_plain: correct multi-block fp16/bf16 results, graph-capturable and faster small-batch merge |
| [pull_request #6589](https://github.com/ROCm/aiter/pull/6589) | merged | available | [FlyDSL] [JIT] Fix Windows build arguments and optional imports |
| [pull_request #6592](https://github.com/ROCm/aiter/pull/6592) | merged | available | [HIP] [Bugfix] Fix topk_sigmoid pybind conversion |
| [issue #6596](https://github.com/ROCm/aiter/issues/6596) | open | discussion | Replace the remaining hand-set checkAllclose tolerances once alignment and the measured error are known |
| [pull_request #6598](https://github.com/ROCm/aiter/pull/6598) | open | available | [FlyDSL] [MoE] Fix stage-1 grid leaving padded intermediate columns unwritten |
| [pull_request #6606](https://github.com/ROCm/aiter/pull/6606) | merged | available | [ASM] Fix gfx950 GQA16 MTP softmax initialization |
| [pull_request #6607](https://github.com/ROCm/aiter/pull/6607) | merged | available | [ASM] [HIP] [CI] [gfx1250] add 192x256 no-ps & fix dispatch for A4W4 |
| [pull_request #6608](https://github.com/ROCm/aiter/pull/6608) | merged | available | [Triton/Gluon] Fix GLM-4.7 MHA benchmark head dimension |
| [pull_request #6616](https://github.com/ROCm/aiter/pull/6616) | merged | available | [MHA] Fix -DONLY_FAV3=0 quoting that breaks the backward JIT build |
| [pull_request #6620](https://github.com/ROCm/aiter/pull/6620) | merged | available | [MoE] Keep the CK-Tile split-k route for SwiGLU MXFP4 callers that leave gate_up_interleave unset (MiniMax-M3 TP8 regression from #6478) |
| [pull_request #6624](https://github.com/ROCm/aiter/pull/6624) | closed | available | fix(dist): log MORI all2all handle creation |
| [pull_request #6626](https://github.com/ROCm/aiter/pull/6626) | closed | available | [Triton/Gluon] [gfx1250] paged MQA logits: 8-token pages; group32 FP8 GEMM; grouped MoE tile_k fix |
| [pull_request #6629](https://github.com/ROCm/aiter/pull/6629) | merged | available | [Triton/Gluon] [Bugfix] Fix gfx1250 gemm_a16w16 dropping output rows past 2**31 bytes |
| [pull_request #6639](https://github.com/ROCm/aiter/pull/6639) | merged | available | [ASM] [HIP] Fix wrong results in gfx942 fp8 persistent / blockscale fused-MoE dispatch |
| [pull_request #6641](https://github.com/ROCm/aiter/pull/6641) | merged | available | [HIP] [Bugfix] scaled_silu_and_mul: device-side scale, fp8 saturation, row bounds |
| [pull_request #6651](https://github.com/ROCm/aiter/pull/6651) | closed | available | [CI] [Test][Perf] op_tests: cut perftest iterations in correctness tests |
| [pull_request #6658](https://github.com/ROCm/aiter/pull/6658) | closed | available | [MoE] Cap the default fused_moe split-K at 15 (KBatch >= 16 gives wrong results) |
| [pull_request #6661](https://github.com/ROCm/aiter/pull/6661) | merged | available | [Triton/Gluon] Fix unified_attention gfx950 wrong output when packed KV cache is 2–4 GiB |
| [pull_request #6663](https://github.com/ROCm/aiter/pull/6663) | merged | available | [FlyDSL] [gfx1250] Fix the dropped K tail and the bias column offset in the grouped MoE TDM GEMM |
| [pull_request #6677](https://github.com/ROCm/aiter/pull/6677) | merged | available | [HIP] [Bugfix] Bound per-tensor quantization vector tails |
| [pull_request #6699](https://github.com/ROCm/aiter/pull/6699) | merged | available | [HIP] fix(custom-ar): gfx1250 fused all-reduce + RMSNorm |
| [pull_request #6700](https://github.com/ROCm/aiter/pull/6700) | merged | available | [JIT] Replay biased interleaved MoE callers again and fix #6362's CI failures |
| [pull_request #6703](https://github.com/ROCm/aiter/pull/6703) | merged | available | [HIP] Fix/mla metadata v1 0 tail |
| [pull_request #6704](https://github.com/ROCm/aiter/pull/6704) | merged | available | [FlyDSL] Fix/flydsl a8w8 tuner gfx942 no async copy |
| [pull_request #6705](https://github.com/ROCm/aiter/pull/6705) | open | available | [Triton/Gluon] [JIT] Fix imports under AITER_TRITON_ONLY=1: fp8 dtype, aiter.dtypes, chip_info |
| [pull_request #6719](https://github.com/ROCm/aiter/pull/6719) | open | available | [Triton] gfx1250: fix MXFP4 quant, RMSNorm and gemm_afp4wfp4 failures with Triton 3.8 |
| [issue #6724](https://github.com/ROCm/aiter/issues/6724) | closed | discussion | [Bug][gfx942] a16w16 stage2 *_reduce kernels are wrong (~99.7% of elements): bf16 mode=reduce still atomic-scatters into an unzeroed buffer |
| [issue #6731](https://github.com/ROCm/aiter/issues/6731) | open | discussion | [Bug] gfx942: persistent bf16 MLA decode (mla_a16w16_qh16_m16x4_n16x1_coex0_mask1_ps) returns wrong output in some calls, nondeterministically |
| [issue #6732](https://github.com/ROCm/aiter/issues/6732) | open | discussion | [Bug] gfx942: fp8 MLA decode mla_a8w8_qh64_qseqlen4_gqaratio16_ps does not apply kv_scale to V |
| [issue #6733](https://github.com/ROCm/aiter/issues/6733) | open | discussion | [Bug] gfx942: non-persistent bf16 MLA decode still wraps past 4 GiB (m16x4/m32x4) and ignores causal at 64/128 heads |
| [issue #6735](https://github.com/ROCm/aiter/issues/6735) | closed | discussion | [Bug] gfx942: CK flash_attn_varlen_func rounds bf16 by truncation (CK_TILE_FLOAT_TO_BFLOAT16_DEFAULT=2), ~4x torch SDPA error at hdim 256 |
| [pull_request #6736](https://github.com/ROCm/aiter/pull/6736) | merged | available | [CK] Use K=128 for gfx950 fp8 stage2 when 256 does not divide inter_dim |
| [pull_request #6750](https://github.com/ROCm/aiter/pull/6750) | merged | available | [ASM] fix(mla): disable spurious [-64,64] output clamp & preserve FP32 deno… |
| [pull_request #6751](https://github.com/ROCm/aiter/pull/6751) | open | available | [Triton/Gluon] Fix fused_qk_norm_rope_group_quant |
| [pull_request #6756](https://github.com/ROCm/aiter/pull/6756) | merged | available | [HIP] fix: gfx1250 LL ar |
| [pull_request #6761](https://github.com/ROCm/aiter/pull/6761) | closed | available | fix(topk_select): never evict the default end-index rows captured by graphs |
| [pull_request #6773](https://github.com/ROCm/aiter/pull/6773) | merged | available | [Triton/Gluon] fix(gfx950): add compat shim for get_scaled_upcast_fp4_scale_layout on upstream Triton |
| [pull_request #6783](https://github.com/ROCm/aiter/pull/6783) | merged | available | [Triton/Gluon] [FlyDSL] fix cuda and dtype assignments in triton UTs |
| [pull_request #6787](https://github.com/ROCm/aiter/pull/6787) | closed | available | satya/fix_test_unified_attention_sparse_mla |
| [pull_request #6788](https://github.com/ROCm/aiter/pull/6788) | closed | available | satya/fix_test_la_paged |
| [pull_request #6789](https://github.com/ROCm/aiter/pull/6789) | closed | available | satya/fix_test_pa_decode |
| [pull_request #6790](https://github.com/ROCm/aiter/pull/6790) | closed | available | satya/fix_test_mha_fp8 |
| [pull_request #6791](https://github.com/ROCm/aiter/pull/6791) | closed | available | satya/fix_test_quant |
| [pull_request #6792](https://github.com/ROCm/aiter/pull/6792) | closed | available | satya/fix_test_paged_attention_output_gate |
| [pull_request #6793](https://github.com/ROCm/aiter/pull/6793) | closed | available | satya/fix_test_chunk_delta_attn_fwd |
| [pull_request #6794](https://github.com/ROCm/aiter/pull/6794) | closed | available | [Triton/Gluon] fix_test_mha_v3 |
| [pull_request #6795](https://github.com/ROCm/aiter/pull/6795) | merged | available | [Triton/Gluon] fix UT leaks |
| [pull_request #6796](https://github.com/ROCm/aiter/pull/6796) | merged | available | [Triton/Gluon] fix mha UT |
| [pull_request #6797](https://github.com/ROCm/aiter/pull/6797) | merged | available | [Triton/Gluon] fix UT leaks |
| [pull_request #6798](https://github.com/ROCm/aiter/pull/6798) | open | available | [HIP] [Bugfix] paged_attention_ll4mi: fix query-head offset for GQA ratios above 16 |
| [pull_request #6799](https://github.com/ROCm/aiter/pull/6799) | closed | available | satya/fix_dtype_leaks_1 |
| [pull_request #6800](https://github.com/ROCm/aiter/pull/6800) | closed | available | satya/fix_dtype_leaks_2 |
| [pull_request #6801](https://github.com/ROCm/aiter/pull/6801) | closed | available | satya/fix_dtype_leaks_3 |
| [pull_request #6802](https://github.com/ROCm/aiter/pull/6802) | closed | available | satya/fix_dtype_leaks_4 |
| [pull_request #6803](https://github.com/ROCm/aiter/pull/6803) | closed | available | satya/fix_dtype_leaks_5 |
| [pull_request #6804](https://github.com/ROCm/aiter/pull/6804) | closed | available | satya/fix_dtype_leaks_6 |
| [pull_request #6805](https://github.com/ROCm/aiter/pull/6805) | closed | available | satya/fix_dtype_leaks_7 |
| [pull_request #6806](https://github.com/ROCm/aiter/pull/6806) | closed | available | satya/fix_dtype_leaks_8 |
| [pull_request #6807](https://github.com/ROCm/aiter/pull/6807) | closed | available | satya/fix_dtype_leaks_9 |
| [pull_request #6811](https://github.com/ROCm/aiter/pull/6811) | merged | available | [HIP] Revert " [Bugfix] Fix topk_sigmoid pybind conversion" |
| [pull_request #6812](https://github.com/ROCm/aiter/pull/6812) | open | available | [CI] Include tests/ directory in test sharding |
| [pull_request #6814](https://github.com/ROCm/aiter/pull/6814) | open | available | [Triton/Gluon] : Benchmarks model config changes(scripts for Semi AgentX and model_config override help fix) |
| [issue #6818](https://github.com/ROCm/aiter/issues/6818) | open | discussion | Fixes from running agentic RL rollouts with SGLang on MI350X / MI355X |
| [pull_request #6833](https://github.com/ROCm/aiter/pull/6833) | merged | available | [Triton/Gluon] [HIP] [FlyDSL] fix(topk): graph-safe end=None; tgemm.mm(out=); one amax floor |
| [pull_request #6834](https://github.com/ROCm/aiter/pull/6834) | merged | available | [HIP] [Bugfix] Fix topk_sigmoid pybind conversion |
| [pull_request #6836](https://github.com/ROCm/aiter/pull/6836) | closed | available | [HIP] [Bugfix] Clamp NaN/Inf in grouped_topk_kernel's biased sigmoid path |
| [pull_request #6841](https://github.com/ROCm/aiter/pull/6841) | merged | available | [ASM] [HIP] Mha v4: LSE on sorted-sparse, kernel race fixes, gfx950 refresh |
| [pull_request #6846](https://github.com/ROCm/aiter/pull/6846) | merged | available | [Triton/Gluon] fix cuda assignments: review follow-up |
| [pull_request #6853](https://github.com/ROCm/aiter/pull/6853) | open | available | [FlyDSL] [Bugfix] gfx950 A16W16: fix int32 C-offset overflow |
| [pull_request #6854](https://github.com/ROCm/aiter/pull/6854) | merged | available | [Triton/Gluon] [Bugfix] Fix uneven split-K bug in fused a8w8 blockscale GEMMs |
| [pull_request #6859](https://github.com/ROCm/aiter/pull/6859) | open | available | [Triton/Gluon] Fix Flash Attention main ci |
| [pull_request #6860](https://github.com/ROCm/aiter/pull/6860) | merged | available | [fix] Clear rocprofiler env vars before spawning mp_tuner workers |
| [pull_request #6874](https://github.com/ROCm/aiter/pull/6874) | merged | available | [Triton/Gluon] Fix gfx950 AFP4WFP4 tiles for Qwen3.8-27B-MXFP4 TP1 |
| [pull_request #6875](https://github.com/ROCm/aiter/pull/6875) | open | available | [Triton/Gluon] Fix model benchmark scripts |
| [pull_request #6877](https://github.com/ROCm/aiter/pull/6877) | open | available | [HIP] Fix the hardcoded die count in the HIP kernels |
| [pull_request #6880](https://github.com/ROCm/aiter/pull/6880) | closed | available | [Triton/Gluon] Fix in-kernel gather for MXFP4 MoE GEMM on gfx1250 |
| [pull_request #6891](https://github.com/ROCm/aiter/pull/6891) | open | available | [HIP] [MLA] Fix dropped and misplaced KV ranges in v1_0 and v1_2 metadata |
| [issue #6892](https://github.com/ROCm/aiter/issues/6892) | closed | discussion | [Issue]: fp8 mla_decode_fwd (mla_decode_stage1_asm_fwd) returns NaN / memory-faults on 512-wide (RoPE-free) MLA rows |
| [pull_request #6895](https://github.com/ROCm/aiter/pull/6895) | merged | available | [Feat] Add tuner event pid recovery and fix deadlock |
| [pull_request #6906](https://github.com/ROCm/aiter/pull/6906) | merged | available | [Bug] Attention with sink shouldn't be dispatched to assembly impl of flash_attn_varlen_func |
| [pull_request #6916](https://github.com/ROCm/aiter/pull/6916) | merged | available | [ASM] [HIP] [FlyDSL] feat: pad-row routing count, custom all_gatherv, MoE quant-sort race fix |
| [issue #6918](https://github.com/ROCm/aiter/issues/6918) | open | discussion | CustomAllreduce: fused_ar_rms reads the wrong peer memory when the eager input pool doesn't start its allocation (IPC offset is always 0) |
| [pull_request #6920](https://github.com/ROCm/aiter/pull/6920) | open | available | [HIP] [Bugfix] Fix LDS races in HIP chunk_gated_delta_rule_fwd_h |
| [pull_request #6925](https://github.com/ROCm/aiter/pull/6925) | merged | available | [Triton/Gluon] Allow a strided feature dim in conv_state for single-token conv1d update |
| [pull_request #6934](https://github.com/ROCm/aiter/pull/6934) | merged | available | [HIP] [CK] Honour row-strided out and route fp16 output off asm rows in a8w8 blockscale bpreshuffle GEMM |
| [pull_request #6942](https://github.com/ROCm/aiter/pull/6942) | merged | available | [Config] [Tuning] [gfx950] Add MiniMax-M3.1 MXFP4 MoE configs (E=128, top-4, TP2/TP4); fix A16W4 tuner checks |
| [pull_request #6951](https://github.com/ROCm/aiter/pull/6951) | open | available | [Triton/Gluon] Fix Triton A8W8 Per-token Preshuffled GEMM |
| [pull_request #6954](https://github.com/ROCm/aiter/pull/6954) | merged | available | [HIP] fix(custom_ar): sum ranks in a fixed order on every reduce path |
| [pull_request #6957](https://github.com/ROCm/aiter/pull/6957) | open | available | [HIP] Fix mHC pre cross-batch numerical consistency on gfx950 |
| [pull_request #6963](https://github.com/ROCm/aiter/pull/6963) | merged | available | [Triton/Gluon] : Fix corner cases for rotating buffer pool size estimate |
| [issue #6964](https://github.com/ROCm/aiter/issues/6964) | open | discussion | [Bug] gfx950 fmha_v3_bwd hd128 a32 psskddv kernel returns wrong dq/dk/dv when seqlen_q == 1 |
| [pull_request #6965](https://github.com/ROCm/aiter/pull/6965) | closed | available | fused_moe: fix device-memory exhaustion crash from the stage-2 reduce target |
| [pull_request #6970](https://github.com/ROCm/aiter/pull/6970) | merged | available | [HIP] [CK] [JIT] [Tuner] Rank accuracy-qualified kernels by package energy |
| [pull_request #6989](https://github.com/ROCm/aiter/pull/6989) | closed | available | fix(gfx1250): honor real token counts in TP grouped MoE routing |
| [pull_request #6999](https://github.com/ROCm/aiter/pull/6999) | merged | available | [Triton/Gluon] [Perf] gfx1250 unified attention 2D: pass num_seqs and block_table_stride at runtime |
| [pull_request #7005](https://github.com/ROCm/aiter/pull/7005) | open | available | [DSV4.1Flash][MoE tuning] MoE tuner fixes for DEP |
| [issue #7007](https://github.com/ROCm/aiter/issues/7007) | open | discussion | [gfx950][MLA] FP8-Q persistent decode mla_a8w8_qh16_qseqlen{2,4} returns wrong, nondeterministic output |
| [pull_request #7010](https://github.com/ROCm/aiter/pull/7010) | open | available | [HIP] fix(fused_moe): give non-persistent per_1x128 1-stage kernels the full-height scale under num_local_tokens |
| [pull_request #7016](https://github.com/ROCm/aiter/pull/7016) | merged | available | [FlyDSL] fix(gfx1250): preserve typed E8M0 scales in MoE routing |
| [pull_request #7033](https://github.com/ROCm/aiter/pull/7033) | open | available | [Triton/Gluon] Fix GLM-5.3 FP8 GEMM batch consistency |
| [pull_request #7047](https://github.com/ROCm/aiter/pull/7047) | merged | available | [Triton/Gluon] Mask OOB e8m0 scales on the ragged-K path of batched_gemm_afp4wfp4 |
| [pull_request #7062](https://github.com/ROCm/aiter/pull/7062) | closed | available | [Test] Regression test for topk_ids tail reads in multi-phase MoE sorting |
| [pull_request #7073](https://github.com/ROCm/aiter/pull/7073) | closed | available | bench_mega_moe: fix kernel table on multi-stream graphs, add --fused_shared_experts |
| [pull_request #7074](https://github.com/ROCm/aiter/pull/7074) | merged | available | bench_mega_moe: fix kernel table on multi-stream graphs, add --fused_shared_experts |
| [pull_request #7076](https://github.com/ROCm/aiter/pull/7076) | open | available | [HIP] [FlyDSL] [JIT] GDN K5 opt: fix tuner BV override; add Qwen3.8-27B gfx950 BV table |
| [pull_request #7085](https://github.com/ROCm/aiter/pull/7085) | merged | available | [HIP] [Bugfix] Keep MX quant-sort and multi-phase MoE sort in bounds under num_local_tokens |
| [pull_request #7089](https://github.com/ROCm/aiter/pull/7089) | open | available | [Fix] Skip empty-work gathers in gfx1250 MLA PS1 |
| [pull_request #7110](https://github.com/ROCm/aiter/pull/7110) | merged | available | [ASM] Fix for num_local_tokens |
| [pull_request #7119](https://github.com/ROCm/aiter/pull/7119) | open | available | [FlyDSL] Fix gfx1250 GEMM output offset overflow |
| [pull_request #7130](https://github.com/ROCm/aiter/pull/7130) | merged | available | [FlyDSL][MoE] Fix gfx1250 HERD decode routing and extend it past 512 experts |
| [pull_request #7136](https://github.com/ROCm/aiter/pull/7136) | open | available | [CK] [CI] [Bugfix] Fix CK-Tile MXFP4 MoE stage1 split-k for unaligned or padded K |
| [pull_request #7143](https://github.com/ROCm/aiter/pull/7143) | closed | available | [FlyDSL] fix(mega_moe): strided A scales on stage1_fused grouped GEMM |
| [pull_request #7147](https://github.com/ROCm/aiter/pull/7147) | merged | available | [FlyDSL] [Bugfix] Fix PA decode scaling and merge alignment |
| [pull_request #7148](https://github.com/ROCm/aiter/pull/7148) | open | available | [JIT] fix(jit): treat a zombie lock holder as dead in FileBaton |
| [pull_request #7149](https://github.com/ROCm/aiter/pull/7149) | merged | available | [HIP] fix(custom_ar): make 6-rank custom collectives correct |
| [issue #7158](https://github.com/ROCm/aiter/issues/7158) | open | discussion | FlyDSL a8w4 MoE stage 1 `t32x128x256_w{2,3,4}_gui_fp8` is nondeterministic: rows 16-31 of a 32-row sorted block get corrupted 4x16 patches (shipped DeepSeek-V4 tuned rows 256/512/1024) |
| [pull_request #7159](https://github.com/ROCm/aiter/pull/7159) | merged | available | [OPUS] Fix CU lookup compatibility and gfx1250 kernel queries |
| [pull_request #7164](https://github.com/ROCm/aiter/pull/7164) | open | available | [HIP] Fix ambiguous HIP error helper lookup in CK-free shim |
| [issue #7194](https://github.com/ROCm/aiter/issues/7194) | closed | discussion | [Triton] batched_gemm_afp4wfp4 outputs NaN for shape B=2 M=256 N=3584 K=2112 on gfx950 |
| [pull_request #7211](https://github.com/ROCm/aiter/pull/7211) | open | available | [Triton/Gluon] [Perf] Use complete split-loop bounds and tune gfx950 GEMM |
| [pull_request #7220](https://github.com/ROCm/aiter/pull/7220) | open | available | fix the _fold_seqlen_indptr perf error |
| [pull_request #7222](https://github.com/ROCm/aiter/pull/7222) | open | available | [FlyDSL] [Fix] Guard dropped expert IDs in fused MoE route and remap |
| [pull_request #7236](https://github.com/ROCm/aiter/pull/7236) | closed | available | [Triton/Gluon] Mask OOB scale loads in batched_gemm_afp4wfp4 when K is not aligned to BLOCK_SIZE_K |
| [issue #7241](https://github.com/ROCm/aiter/issues/7241) | closed | discussion | FlyDSL int32 overflow in grouped_gemm_mxfp4 arena_handle on gfx1250 EP4 DSR1 |
| [pull_request #7251](https://github.com/ROCm/aiter/pull/7251) | open | available | [FlyDSL] [Fix] Honor omitted valid-route counts in EP routing |
| [pull_request #7252](https://github.com/ROCm/aiter/pull/7252) | open | available | [FlyDSL] [Perf] Reduce scan barriers in gfx1250 fused TP routing |
| [pull_request #7263](https://github.com/ROCm/aiter/pull/7263) | open | available | [FlyDSL] [Fix] Use legal buffer access widths for vec8 MoE gather-reduce |
| [pull_request #7266](https://github.com/ROCm/aiter/pull/7266) | open | available | [Triton] ep_sort_routing: barrier before the last-CTA ticket (scratch race on gfx1250) |
| [issue #7278](https://github.com/ROCm/aiter/issues/7278) | open | discussion | [Issue]: Triton MHA prefill attn_fwd (flash_attn_triton_amd) computes q/k/v/out row offsets in int32, which overflow for tensors above 2^31 elements |
| [pull_request #7281](https://github.com/ROCm/aiter/pull/7281) | open | available | [Triton/Gluon] Mask OOB e8m0 scales on the ragged-K path of fused_gemm_afp4wfp4_mul_add and split_cat |
| [pull_request #7298](https://github.com/ROCm/aiter/pull/7298) | merged | available | [Fix] Build DeepSeek RoPE caches on the default device, not hard-coded cuda |
| [pull_request #7299](https://github.com/ROCm/aiter/pull/7299) | merged | available | [FlyDSL] Fix grouped GEMM C ABI overflow for large EP buffers |
| [pull_request #7311](https://github.com/ROCm/aiter/pull/7311) | merged | available | [Triton/Gluon] fix: remove exact-M RMSNorm forward specialization |
| [pull_request #7331](https://github.com/ROCm/aiter/pull/7331) | merged | available | [FlyDSL] [CI] Conv3d: default to representative Wan correctness, move full matrix to perf mode |
| [pull_request #7334](https://github.com/ROCm/aiter/pull/7334) | closed | available | [FlyDSL] [Fix] Stub the raw stream query in the AOT dry run |
| [pull_request #7349](https://github.com/ROCm/aiter/pull/7349) | open | available | [FlyDSL] Fix LDS race in MoE sorting p23 kernel |
| [issue #7350](https://github.com/ROCm/aiter/issues/7350) | closed | discussion | [Issue]: FlyDSL fused_compress_attn corrupts the first compressed entry of each sequence (negative-history state-cache iterations) |
| [pull_request #7351](https://github.com/ROCm/aiter/pull/7351) | closed | available | [FlyDSL] [Bugfix] Fix first-entry corruption in fused_compress_attn |
| [issue #7352](https://github.com/ROCm/aiter/issues/7352) | open | discussion | [Issue]: FlyDSL MoE sorting p23_kernel reuses cumsum LDS without a barrier (unmasked read/reuse race) |
| [issue #7354](https://github.com/ROCm/aiter/issues/7354) | open | discussion | [Issue]: FlyDSL MoE sorting shares one cached multiphase workspace across calls, so concurrently replayed graphs corrupt each other's sort |
| [pull_request #7365](https://github.com/ROCm/aiter/pull/7365) | merged | available | [FlyDSL] [AMD][DSV4] fix: drop expert -1 pad routes in the fused TP route/psumkernel |
| [pull_request #7367](https://github.com/ROCm/aiter/pull/7367) | closed | available | [fix] Size the custom all-reduce input pool from AITER_CAR_POOL_BYTES |
| [pull_request #7397](https://github.com/ROCm/aiter/pull/7397) | closed | available | [HIP] Fold gfx1250 fused AR end barriers into kernels |
| [pull_request #7416](https://github.com/ROCm/aiter/pull/7416) | open | available | [Triton/Gluon] [Kernel] Add fused_mixed_sample: tiled exponential-race sampling with greedy override |
| [pull_request #7417](https://github.com/ROCm/aiter/pull/7417) | open | available | [Triton/Gluon] fixed a moe bug related to swiglu on gfx1250 |
| [pull_request #7419](https://github.com/ROCm/aiter/pull/7419) | open | available | [FlyDSL] [gfx1250] Fix a K-split race in the fused EP psum-quant kernel, and enable the fusion off the grouped dispatch path |
| [pull_request #7438](https://github.com/ROCm/aiter/pull/7438) | merged | available | [CI] Fix flash attention Windows smoke checkout |
| [pull_request #7445](https://github.com/ROCm/aiter/pull/7445) | open | available | perf(custom-ar): drop the gfx1250 fused AR final barrier |
| [pull_request #7472](https://github.com/ROCm/aiter/pull/7472) | merged | available | [Triton/Gluon] unified_attention: keep 3D split-KV padding rows from storing segment stats |
| [pull_request #7474](https://github.com/ROCm/aiter/pull/7474) | open | available | [MHA] Fix flash_attn_varlen_func with block_table (paged KV) |
| [pull_request #7487](https://github.com/ROCm/aiter/pull/7487) | merged | available | [HIP] [JIT] gfx1250 mha: fix the CK JIT builds and route the Python backward to asm |
| [pull_request #7500](https://github.com/ROCm/aiter/pull/7500) | open | available | [FlyDSL] [MoE] Support row-strided MXFP4 activations |
| [pull_request #7509](https://github.com/ROCm/aiter/pull/7509) | open | available | [OPUS] [Bugfix] Fix LDS race in gfx942 A8W8 blockscale B-preshuffle GEMM |
| [issue #7512](https://github.com/ROCm/aiter/issues/7512) | open | discussion | gfx1250 Gluon unified attention 2D: LDS-staged TDM store writes a stale output tile on decode |
| [pull_request #7518](https://github.com/ROCm/aiter/pull/7518) | open | available | [Triton/Gluon] Cast strides to int64 in MHA prefill attn_fwd to prevent overflow |
| [issue #7519](https://github.com/ROCm/aiter/issues/7519) | open | discussion | [Issue]: two-stage DSv4 compressor ignores overlap and writes a wrong KV cache for cr=4 layers |
| [issue #7520](https://github.com/ROCm/aiter/issues/7520) | open | discussion | [Issue]: two-stage DSv4 compressor does not validate compress_scratch (wrong dtype silently changes results, short buffer writes OOB) |
| [pull_request #7540](https://github.com/ROCm/aiter/pull/7540) | merged | available | [HIP] Fix/7534 moe sorting opus gfx1250 |
| [pull_request #7556](https://github.com/ROCm/aiter/pull/7556) | open | available | [FlyDSL] [QSA] Sparse prefill attention on gfx950: union and packed-direct ports, strided K/V, routing |
| [pull_request #7561](https://github.com/ROCm/aiter/pull/7561) | open | available | [FlyDSL] [AOT] Fix mm out_dtype replay on torch 2.9.1 |
| [pull_request #7562](https://github.com/ROCm/aiter/pull/7562) | closed | available | [FlyDSL] [AOT] Fix the dry run on GPU-less runners and with torch 2.9 |
| [pull_request #7567](https://github.com/ROCm/aiter/pull/7567) | open | available | [FlyDSL] [Bugfix] Fix MoE XCD swizzle on grids not divisible by 8 |
| [pull_request #7574](https://github.com/ROCm/aiter/pull/7574) | merged | available | [ASM] Fix LDS race between V reads and R re-layout in gfx950 BF16 QH3… |
| [pull_request #7583](https://github.com/ROCm/aiter/pull/7583) | merged | available | [FlyDSL] Fix main CI: missing DROPPED_ROUTE_ROW import in moe_contiguous_psum |
| [issue #7592](https://github.com/ROCm/aiter/issues/7592) | open | discussion | NameError: DROPPED_ROUTE_ROW not defined in moe_contiguous_psum.py (TP4 mode crash) |
| [issue #7604](https://github.com/ROCm/aiter/issues/7604) | open | discussion | [Issue]: [gfx1250] DeepSeek-V4-Pro accuracy collapses under sustained load: TDM-store stale LDS in MoE GEMMs + compressor masked loads spread one NaN to every request |
| [pull_request #7607](https://github.com/ROCm/aiter/pull/7607) | open | available | [Triton/Gluon] [gfx1250] MLA decode: non-power-of-2 splits, BF16 partials and a one-barrier P exchange |
| [pull_request #7612](https://github.com/ROCm/aiter/pull/7612) | open | available | [Bugfix] MHA varlen forward: copy inputs with a zero stride before dispatch |
| [pull_request #7615](https://github.com/ROCm/aiter/pull/7615) | merged | available | review-pr: the queue notice was wrong in both directions |
| [pull_request #7617](https://github.com/ROCm/aiter/pull/7617) | merged | available | [ASM] [Bugfix] Fix LDS race in gfx950 FP8 QH16 qseqlen1 MLA decode |
| [pull_request #7621](https://github.com/ROCm/aiter/pull/7621) | open | available | [ASM] Fix LDS races in gfx950 FP8 QH16 qseqlen2 MLA decode |
| [pull_request #7622](https://github.com/ROCm/aiter/pull/7622) | merged | available | [ASM] Fix LDS races in gfx950 FP8 QH16 qseqlen1 persistent MLA decode |
| [pull_request #7623](https://github.com/ROCm/aiter/pull/7623) | open | available | [ASM] Fix MFMA operand race in gfx950 FP8 QH16 qseqlen4 v3 MLA decode |
| [issue #7631](https://github.com/ROCm/aiter/issues/7631) | open | discussion | [gfx950] mla_dec_stage1_bf16_a16w16_subQ128_mqa128.co gives nondeterministic, wrong output when a workgroup handles more than 48 KV tokens |
| [pull_request #7637](https://github.com/ROCm/aiter/pull/7637) | open | available | [Triton/Gluon] gemm_a16w16_atomic: fix wrong results when the split-K length is not a multiple of BLOCK_SIZE_K |
| [issue #7639](https://github.com/ROCm/aiter/issues/7639) | open | discussion | [MLA][gfx950] non-persistent fp8 gqa16 qlen 3-4 (mla_a8w8_qh64_qseqlen4_gqaratio16) computes only KV split 0 and writes the partials into the wrong cells |
| [pull_request #7640](https://github.com/ROCm/aiter/pull/7640) | open | available | [HIP] fix(moe_sorting): pad ids name the tensor's height, not num_local_tokens |
| [pull_request #7645](https://github.com/ROCm/aiter/pull/7645) | merged | available | [CI] Fix SGLang downstream human-eval patches for $CI_CONTAINER_NAME |
| [pull_request #7647](https://github.com/ROCm/aiter/pull/7647) | merged | available | MHA v4: fix torch 2.10 Dynamo graph break |
| [issue #7711](https://github.com/ROCm/aiter/issues/7711) | open | discussion | Tracking issue for #7341: allowlist dtype bug + CI red on MoE 2-stage full-matrix job |
| [issue #7737](https://github.com/ROCm/aiter/issues/7737) | open | discussion | [Issue]: Triton MHA backward kernels (flash_attn_triton_amd/bwd.py) compute offsets in int32, overflowing for tensors above 2^31 elements |
| [pull_request #7741](https://github.com/ROCm/aiter/pull/7741) | open | available | Fix/jit runtime arch fullgraph |
| [pull_request #7742](https://github.com/ROCm/aiter/pull/7742) | open | available | [Triton/Gluon] Cast strides to int64 in MHA backward kernels to prevent overflow |
| [pull_request #7748](https://github.com/ROCm/aiter/pull/7748) | merged | available | [CI] [DI] Fix AITER vLLM & ATOM workflows. |
| [pull_request #7750](https://github.com/ROCm/aiter/pull/7750) | open | available | [Bugfix] Fix wrong GLM-5 FP8 MoE output on gfx942 at 9-16 tokens |
| [pull_request #7765](https://github.com/ROCm/aiter/pull/7765) | open | available | [FlyDSL] fix aot/flydsl/mxfp4_moe.py test |
| [pull_request #7767](https://github.com/ROCm/aiter/pull/7767) | open | available | gfx1250-strict enablment fixes |
| [pull_request #7774](https://github.com/ROCm/aiter/pull/7774) | merged | available | [FlyDSL] Fix a16wfp4 stage2 cache-key test for FlyDSL 0.5.0 |
| [issue #7777](https://github.com/ROCm/aiter/issues/7777) | open | discussion | [Issue]: pa_decode_sparse fp8 and v4-unified paths wrong at kv_len=136 on gfx1250; with_extra fails |
| [pull_request #7790](https://github.com/ROCm/aiter/pull/7790) | closed | available | [FlyDSL] Fix and efficiently initialize A8W4 MoE stage1 padding |
| [pull_request #7796](https://github.com/ROCm/aiter/pull/7796) | open | available | [FlyDSL] Fix and efficiently initialize A8W4 MoE stage1 padding |
| [pull_request #7797](https://github.com/ROCm/aiter/pull/7797) | open | available | [FlyDSL] [Fix] Cap gfx1250 PA tile kernels at 256 VGPRs |
| [pull_request #7804](https://github.com/ROCm/aiter/pull/7804) | merged | available | [FlyDSL] Fix attention A2A MX Q-scale backing for mha_v4 query-tile gather |
| [issue #7811](https://github.com/ROCm/aiter/issues/7811) | open | discussion | fmha_v3_varlen_fwd ASM kernel (fmha_fwd_hd128_bf16_causal_group) crashes with GPU memory access fault on paged KV cache — block_table validated but never passed to kernel-argument builder |
| [pull_request #7812](https://github.com/ROCm/aiter/pull/7812) | open | available | [FlyDSL] [Fix] gfx1250 paged FP8 MQA logits: read index rows padded past 132 bytes |
| [pull_request #7823](https://github.com/ROCm/aiter/pull/7823) | open | available | [Triton/Gluon] [gfx950] Fix LDS WAR race in single-warp fp8_mqa_logits |
